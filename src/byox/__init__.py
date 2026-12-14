"""BYOX - Build-Your-Own-X Canonical Systems Suite & Workbench."""

from .benchmarks.metrics import BenchmarkResult
from .benchmarks.runner import run_all_benchmarks
from .workbench import BYOXWorkbench

__version__ = "1.0.0"

__all__ = [
    "BYOXWorkbench",
    "BenchmarkResult",
    "run_all_benchmarks",
]
