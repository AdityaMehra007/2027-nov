import ctypes
import logging
import shutil
import sys
import time
from typing import Any

from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session, text

logger = logging.getLogger(__name__)


def _measure_process_rss_mb() -> float:
    """Measure current process resident set size (RSS) in MiB using psutil or OS stdlib primitives."""
    try:
        import psutil
        return round(psutil.Process().memory_info().rss / (1024 ** 2), 2)
    except (ImportError, OSError, RuntimeError) as exc:
        logger.debug("psutil unavailable, falling back to OS memory probes: %s", exc)

    if sys.platform == "win32":
        try:
            from ctypes import wintypes

            class _ProcessMemoryCounters(ctypes.Structure):
                _fields_ = [
                    ("cb", wintypes.DWORD),
                    ("PageFaultCount", wintypes.DWORD),
                    ("PeakWorkingSetSize", ctypes.c_size_t),
                    ("WorkingSetSize", ctypes.c_size_t),
                    ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                    ("PagefileUsage", ctypes.c_size_t),
                    ("PeakPagefileUsage", ctypes.c_size_t),
                ]

            kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
            kernel32.GetCurrentProcess.argtypes = []
            kernel32.GetCurrentProcess.restype = wintypes.HANDLE

            get_mem_info = getattr(kernel32, "K32GetProcessMemoryInfo", None)
            if get_mem_info is None:
                psapi = ctypes.WinDLL("psapi", use_last_error=True)
                get_mem_info = psapi.GetProcessMemoryInfo
            get_mem_info.argtypes = [
                wintypes.HANDLE,
                ctypes.POINTER(_ProcessMemoryCounters),
                wintypes.DWORD,
            ]
            get_mem_info.restype = wintypes.BOOL

            counters = _ProcessMemoryCounters()
            counters.cb = ctypes.sizeof(counters)
            handle = kernel32.GetCurrentProcess()
            if get_mem_info(handle, ctypes.byref(counters), counters.cb):
                return round(counters.WorkingSetSize / (1024 ** 2), 2)
        except (OSError, RuntimeError, AttributeError, ValueError) as exc:
            logger.debug("Windows memory counter fallback failed: %s", exc)
    else:
        try:
            with open("/proc/self/statm", "r", encoding="utf-8") as f:
                rss_pages = int(f.read().split()[1])
            import os
            page_size = os.sysconf("SC_PAGE_SIZE")
            return round((rss_pages * page_size) / (1024 ** 2), 2)
        except (OSError, ValueError, RuntimeError, AttributeError) as exc:
            logger.debug("/proc/self/statm probe failed: %s", exc)
        try:
            import resource
            ru_maxrss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            divisor = (1024 ** 2) if sys.platform == "darwin" else 1024
            return round(ru_maxrss / divisor, 2)
        except (ImportError, OSError, RuntimeError) as exc:
            logger.debug("resource.getrusage probe failed: %s", exc)

    return 0.0


class HealthDiagnostics:
    """Evaluates host system resources, database connectivity, and subsystem integrity."""

    def __init__(self, session: Session):
        self.session = session

    def run_diagnostics(self) -> dict[str, Any]:
        # 1. Database check
        db_status = "HEALTHY"
        try:
            self.session.exec(text("SELECT 1"))
        except (SQLAlchemyError, OSError, RuntimeError, ValueError) as e:
            db_status = f"ERROR: {e!s}"

        # 2. Disk space
        _total, _used, free = shutil.disk_usage(".")
        free_gb = round(free / (1024 ** 3), 2)

        # 3. Memory usage
        mem_mb = _measure_process_rss_mb()

        overall = "OK" if db_status == "HEALTHY" and free_gb > 1.0 else "DEGRADED"

        return {
            "timestamp": time.time(),
            "overall_status": overall,
            "database_status": db_status,
            "memory_usage_mb": mem_mb,
            "disk_available_gb": free_gb
        }
