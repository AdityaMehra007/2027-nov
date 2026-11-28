#!/usr/bin/env python3
"""Materialize and verify all 300 Cosmos-300 runnable project packages on disk."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
def main() -> int:
    if str(SRC) not in sys.path:
        sys.path.insert(0, str(SRC))

    from omniverse.cosmos300 import Cosmos300Engine
    from omniverse.cosmos300.materializer import materialize_cosmos_300

    parser = argparse.ArgumentParser(description="Materialize Cosmos-300 300-project ecosystem")
    parser.add_argument(
        "--output-dir",
        default=str(ROOT / "dist" / "cosmos_300_projects"),
        help="Target directory for the 300 project packages",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="Execute all 300 projects and verify unbroken SHA-256 chain after materialization",
    )
    args = parser.parse_args()

    manifest = materialize_cosmos_300(output_dir=Path(args.output_dir))
    payload = {"materialization": manifest}
    if args.verify:
        engine = Cosmos300Engine(strict_governance=True)
        payload["verification"] = engine.execute_all(primary=12, secondary=4)

    print(json.dumps(payload, indent=2))
    if manifest["empty_files"] != 0 or manifest["placeholder_violations"] != 0:
        return 1
    if args.verify and (
        payload["verification"]["invariants_passed"] != 300
        or not payload["verification"]["chain_intact"]
    ):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
