"""Deterministic materializer creating 300 runnable project packages on disk."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Iterable

from omniverse.cosmos300.catalog import COSMOS_300_CATALOG
from omniverse.cosmos300.models import Project300Spec

FORBIDDEN_TOKENS = ("unimplemented!()", "todo!()", "NotImplementedError", "TODO:")


def _render_spec_json(spec: Project300Spec) -> str:
    payload = {
        "project_id": spec.project_id,
        "slug": spec.slug,
        "name": spec.name,
        "level": spec.level.value,
        "domain_code": spec.domain_code,
        "domain_name": spec.domain_name,
        "core_alignment": spec.core_alignment.value,
        "governance": spec.governance.value,
        "algorithm": spec.algorithm,
        "metric_name": spec.metric_name,
        "invariant_name": spec.invariant_name,
        "displaces": spec.displaces,
        "sla_ms": spec.sla_ms,
    }
    return json.dumps(payload, indent=2) + "\n"


def _render_engine_py(spec: Project300Spec) -> str:
    return (
        '"""Standalone executable entrypoint for Cosmos-300 Project '
        f"#{spec.project_id:03d}: {spec.name} ({spec.slug})."
        '"""\n\n'
        "from __future__ import annotations\n\n"
        "import json\n"
        "import sys\n"
        "from pathlib import Path\n\n"
        "def _ensure_src_on_path() -> None:\n"
        "    for parent in Path(__file__).resolve().parents:\n"
        '        candidate = parent / "src"\n'
        '        if (candidate / "omniverse" / "cosmos300").exists():\n'
        "            if str(candidate) not in sys.path:\n"
        "                sys.path.insert(0, str(candidate))\n"
        "            return\n\n"
        "def run_system(primary: int = 12, secondary: int = 4) -> dict:\n"
        f'    """Execute Cosmos-300 system #{spec.project_id:03d} ({spec.slug}) with verified invariants."""\n'
        "    _ensure_src_on_path()\n"
        "    from omniverse.cosmos300 import Cosmos300Engine\n\n"
        "    engine = Cosmos300Engine(strict_governance=True)\n"
        f"    res = engine.execute_project({spec.project_id}, params={{'primary': primary, 'secondary': secondary}})\n"
        "    return res.to_dict()\n\n"
        'if __name__ == "__main__":\n'
        "    print(json.dumps(run_system(), indent=2))\n"
    )


def _render_readme_md(spec: Project300Spec) -> str:
    return (
        f"# Cosmos-300 Project #{spec.project_id:03d}: {spec.name}\n\n"
        f"- **Slug:** `{spec.slug}`\n"
        f"- **Mastery Level:** `{spec.level.value}`\n"
        f"- **Domain:** `{spec.domain_code}` — {spec.domain_name}\n"
        f"- **Dual-Core Alignment:** `{spec.core_alignment.value}`\n"
        f"- **Governance Class:** `{spec.governance.value}`\n"
        f"- **Algorithm:** {spec.algorithm}\n"
        f"- **Primary Metric:** `{spec.metric_name}`\n"
        f"- **Mathematical Invariant:** `{spec.invariant_name}`\n"
        f"- **Displaces Legacy Stack:** {spec.displaces}\n"
        f"- **Target P99 SLA:** `< {spec.sla_ms} ms`\n\n"
        "## Execute Standalone\n\n"
        "```bash\n"
        "python engine.py\n"
        "```\n"
    )


def _audit_tree(root: Path, expected_dirs: Iterable[Path]) -> tuple[int, int]:
    empty_files = 0
    placeholder_violations = 0
    for proj_dir in expected_dirs:
        for fname in ("spec.json", "engine.py", "README.md"):
            fpath = proj_dir / fname
            if not fpath.exists() or fpath.stat().st_size == 0:
                empty_files += 1
                continue
            content = fpath.read_text(encoding="utf-8")
            if any(tok in content for tok in FORBIDDEN_TOKENS):
                placeholder_violations += 1
    _ = root
    return empty_files, placeholder_violations


def materialize_cosmos_300(output_dir: Path | str = Path("dist/cosmos_300_projects")) -> Dict[str, Any]:
    """Generate all 300 Cosmos project directories and audit every file for zero placeholders."""
    target_root = Path(output_dir)
    target_root.mkdir(parents=True, exist_ok=True)

    proj_dirs: list[Path] = []
    files_written = 0
    for spec in COSMOS_300_CATALOG:
        proj_dir = target_root / f"{spec.project_id:03d}-{spec.slug}"
        proj_dir.mkdir(parents=True, exist_ok=True)
        (proj_dir / "spec.json").write_text(_render_spec_json(spec), encoding="utf-8")
        (proj_dir / "engine.py").write_text(_render_engine_py(spec), encoding="utf-8")
        (proj_dir / "README.md").write_text(_render_readme_md(spec), encoding="utf-8")
        proj_dirs.append(proj_dir)
        files_written += 3

    empty_files, placeholder_violations = _audit_tree(target_root, proj_dirs)
    return {
        "output_dir": str(target_root.resolve()),
        "total_projects": len(proj_dirs),
        "total_files": files_written,
        "empty_files": empty_files,
        "placeholder_violations": placeholder_violations,
    }
