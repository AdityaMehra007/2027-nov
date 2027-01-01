#!/usr/bin/env python3
"""One-command cross-platform development environment doctor (L01-14).

Supports `--check` (non-interactive exit code 0 when required tools pass)
and `--format json|text`.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import platform
import shutil
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

REQUIRED_TOOLS = ("python3", "git")
OPTIONAL_TOOLS = ("node", "npm", "gh", "go", "cargo", "docker", "ruff", "pytest")
KEY_FILES = (
    "AGENTS.md",
    "SECURITY.md",
    "pyproject.toml",
    ".gitignore",
    ".editorconfig",
    ".pre-commit-config.yaml",
    "Makefile",
)


def _probe_tool(name: str) -> dict[str, object]:
    exe = shutil.which(name)
    if exe is None and name == "python3":
        exe = shutil.which("python")
    if exe is None:
        return {"name": name, "found": False, "path": None, "version": None}
    version = None
    with contextlib.suppress(OSError, subprocess.SubprocessError):
        flag = "version" if name == "go" else "--version"
        proc = subprocess.run(
            [exe, flag],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        out = (proc.stdout or proc.stderr or "").strip().splitlines()
        if out:
            version = out[0][:120]
    return {"name": name, "found": True, "path": exe, "version": version}


def run_doctor(repo_root: Path | str = ".") -> dict[str, object]:
    """Inspect toolchains, disk headroom, and key repo hygiene files."""
    root = Path(repo_root).resolve()
    required = [_probe_tool(t) for t in REQUIRED_TOOLS]
    optional = [_probe_tool(t) for t in OPTIONAL_TOOLS]
    files = {rel: (root / rel).is_file() for rel in KEY_FILES}
    disk = shutil.disk_usage(root)

    missing_required = [t["name"] for t in required if not t["found"]]
    missing_files = [rel for rel, present in files.items() if not present]
    healthy = len(missing_required) == 0

    return {
        "timestamp_utc": datetime.now(UTC).isoformat(),
        "repo_root": str(root),
        "platform": platform.platform(),
        "python_executable": sys.executable,
        "cpu_count": os.cpu_count() or 1,
        "disk_free_gb": round(disk.free / (1024**3), 2),
        "healthy": healthy,
        "missing_required_tools": missing_required,
        "missing_key_files": missing_files,
        "required_tools": required,
        "optional_tools": optional,
        "key_files": files,
    }


def _format_text(report: dict[str, object]) -> str:
    lines = [
        f"OMNIVERSE Dev Doctor: {'OK' if report['healthy'] else 'FAIL'}",
        f"Root: {report['repo_root']}",
        f"Platform: {report['platform']} | CPUs: {report['cpu_count']} | Disk free: {report['disk_free_gb']} GB",
        "",
        "Tools:",
    ]
    for section in ("required_tools", "optional_tools"):
        for tool in report[section]:  # type: ignore[index]
            tag = "OK" if tool["found"] else "MISSING"
            ver = f" ({tool['version']})" if tool["version"] else ""
            lines.append(f"  [{tag}] {tool['name']}{ver}")
    lines.append("")
    lines.append("Key Files:")
    for rel, present in report["key_files"].items():  # type: ignore[union-attr]
        lines.append(f"  [{'OK' if present else 'MISS'}] {rel}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "encoding") and sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        with contextlib.suppress(AttributeError, OSError, ValueError):
            sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="OMNIVERSE cross-platform dev environment doctor.")
    parser.add_argument("--root", default=".", help="Repository root to inspect")
    parser.add_argument("--check", action="store_true", help="Non-interactive check mode (exit 0 if healthy)")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)

    report = run_doctor(args.root)
    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        print(_format_text(report))
    return 0 if report["healthy"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
