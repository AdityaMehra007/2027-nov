"""Executable verification script for Skill #42: global-tech-empire-os (PROJECT OMEGA V19B)."""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))


def main() -> None:
    from omniverse.tech_empire_v19b.engine import TechEmpireV19BEngine
    from omniverse.tech_empire_v19b.prompt_compiler import (
        compile_portable_v19b_tech_empire_prompt,
    )

    eng = TechEmpireV19BEngine(repo_root=REPO_ROOT)
    ov = eng.get_overview()
    bp = eng.architect_company_blueprint(
        company_mode="HYBRID_EMPIRE",
        target_scale="GLOBAL_CONGLOMERATE",
        budget_usd=50_000_000.0,
        hitl_approved=False,
    )
    with tempfile.TemporaryDirectory() as tmp:
        sim = eng.run_empire_simulation(
            company_mode="HYBRID_EMPIRE",
            target_scale="HYPERSCALE",
            budget_usd=10_000_000.0,
            db_path=Path(tmp) / "skill_sim.db",
            hitl_approved=False,
        )
    portable = compile_portable_v19b_tech_empire_prompt(repo_root=REPO_ROOT)

    assert ov["totals"]["flagship_projects_count"] == 24
    assert ov["totals"]["org_archetypes_count"] == 18
    assert ov["totals"]["company_engines_count"] == 12
    assert bp["accounting"]["real_settled_revenue_inr"] == 0.0
    assert sim["mode"] == "SANDBOX_SIMULATION_ONLY"
    assert sim["hash_chain_intact"] is True
    assert sim["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert portable["byte_count"] >= 16_000

    print(
        json.dumps(
            {
                "skill": "global-tech-empire-os",
                "status": "VERIFIED",
                "flagship_projects_count": ov["totals"]["flagship_projects_count"],
                "org_archetypes_count": ov["totals"]["org_archetypes_count"],
                "company_engines_count": ov["totals"]["company_engines_count"],
                "simulation_hash_chain": sim["hash_chain_intact"],
                "real_settled_revenue_inr": sim["accounting"]["real_settled_revenue_inr"],
                "portable_prompt_bytes": portable["byte_count"],
                "hitl_gate": sim["security_governor"]["status"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
