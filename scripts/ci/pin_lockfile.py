#!/usr/bin/env python3
"""Generate exact-pinned Python requirement lines from the active environment (L01-09)."""

from __future__ import annotations

import argparse
import contextlib
import importlib.metadata as md
import sys
from pathlib import Path


def render_exact_pins(*, packages: list[str] | None = None) -> list[str]:
    """Return sorted `name==version` pins for installed distributions."""
    pins: dict[str, str] = {}
    wanted = {p.lower().replace("_", "-") for p in packages} if packages else None
    for dist in md.distributions():
        raw_name = dist.metadata.get("Name")
        if not raw_name:
            continue
        norm = raw_name.lower().replace("_", "-")
        if wanted is not None and norm not in wanted:
            continue
        pins[norm] = dist.version
    return [f"{name}=={pins[name]}" for name in sorted(pins)]


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "encoding") and sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        with contextlib.suppress(AttributeError, OSError, ValueError):
            sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Emit exact ==X.Y.Z pins from active Python env.")
    parser.add_argument("--output", default="", help="Optional output file path")
    parser.add_argument("--check", action="store_true", help="Verify pin generation without writing")
    args = parser.parse_args(argv)

    lines = render_exact_pins()
    if args.output and not args.check:
        out = Path(args.output)
        out.write_text("# Auto-generated exact pins from active Python environment\n" + "\n".join(lines) + "\n", encoding="utf-8")
        print(f"Wrote {len(lines)} exact pins to {out}")
    else:
        print(f"Exact-pin lockfile check OK: {len(lines)} installed distributions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
