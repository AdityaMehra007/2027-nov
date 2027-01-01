#!/usr/bin/env python3
"""Deterministic CycloneDX 1.5 JSON SBOM generator (L03-16).

Builds a reproducible SBOM from `pyproject.toml` dependencies (and optionally
installed Python distributions) using pure stdlib (`tomllib`, `importlib.metadata`).
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import importlib.metadata as md
import json
import re
import sys
import tomllib
from pathlib import Path

_DEP_NAME_RE = re.compile(r"^\s*([A-Za-z0-9_.-]+)(?:\[[^\]]+\])?\s*(.*)$")


def _parse_req_spec(spec: str) -> tuple[str, str]:
    match = _DEP_NAME_RE.match(spec)
    if not match:
        return spec.strip(), ""
    return match.group(1).lower().replace("_", "-"), match.group(2).strip()


def generate_cyclonedx_sbom(
    repo_root: Path | str = ".",
    *,
    include_installed: bool = True,
) -> dict[str, object]:
    """Generate a deterministic CycloneDX 1.5 SBOM dictionary."""
    root = Path(repo_root).resolve()
    components: dict[str, dict[str, str]] = {}
    project_name = root.name
    project_version = "0.0.0"

    pyproject = root / "pyproject.toml"
    if pyproject.is_file():
        data = tomllib.loads(pyproject.read_text(encoding="utf-8"))
        proj = data.get("project", {})
        if isinstance(proj, dict):
            project_name = str(proj.get("name", project_name))
            project_version = str(proj.get("version", project_version))
            for raw_dep in proj.get("dependencies", []):
                if not isinstance(raw_dep, str):
                    continue
                name, constraint = _parse_req_spec(raw_dep)
                components[name] = {
                    "type": "library",
                    "name": name,
                    "version": constraint or "unspecified",
                    "purl": f"pkg:pypi/{name}",
                }

    if include_installed:
        for dist in md.distributions():
            raw_name = dist.metadata.get("Name")
            if not raw_name:
                continue
            name = raw_name.lower().replace("_", "-")
            version = dist.version or "unspecified"
            components[name] = {
                "type": "library",
                "name": name,
                "version": version,
                "purl": f"pkg:pypi/{name}@{version}",
            }

    ordered = [components[k] for k in sorted(components)]
    body_bytes = json.dumps(ordered, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(body_bytes).hexdigest()

    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.5",
        "serialNumber": f"urn:uuid:{digest[:8]}-{digest[8:12]}-{digest[12:16]}-{digest[16:20]}-{digest[20:32]}",
        "version": 1,
        "metadata": {
            "component": {
                "type": "application",
                "name": project_name,
                "version": project_version,
            }
        },
        "components": ordered,
    }


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "encoding") and sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        with contextlib.suppress(AttributeError, OSError, ValueError):
            sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Generate a deterministic CycloneDX 1.5 SBOM.")
    parser.add_argument("--root", default=".", help="Repository root")
    parser.add_argument("--output", default="", help="Optional output JSON path")
    parser.add_argument("--no-installed", action="store_true", help="Read declared deps only")
    parser.add_argument("--check", action="store_true", help="Verify generation succeeds without writing")
    args = parser.parse_args(argv)

    sbom = generate_cyclonedx_sbom(args.root, include_installed=not args.no_installed)
    rendered = json.dumps(sbom, indent=2) + "\n"
    if args.output and not args.check:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(rendered, encoding="utf-8")
        print(f"Wrote CycloneDX SBOM ({len(sbom['components'])} components) to {out}")  # type: ignore[arg-type]
    else:
        print(f"CycloneDX 1.5 SBOM OK: {len(sbom['components'])} components")  # type: ignore[arg-type]
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
