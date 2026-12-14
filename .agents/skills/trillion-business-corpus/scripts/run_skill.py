"""Executable verification script for Skill #35: trillion-business-corpus (PROJECT OMEGA V12B)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))


def main() -> None:
    from omniverse.trillion_conglomerate.engine import TrillionConglomerateEngine
    from omniverse.trillion_conglomerate.prompt_compiler import (
        compile_standalone_portable_conglomerate_prompt,
    )

    eng = TrillionConglomerateEngine(repo_root=REPO_ROOT)
    econ = eng.compute_cost_to_price_unit_economics(unit_cost_price_usd=350.0, unit_selling_price_usd=1800.0, monthly_units=250)
    os_res = eng.run_conglomerate_os(hitl_approved=False)
    portable = compile_standalone_portable_conglomerate_prompt(repo_root=REPO_ROOT)

    assert econ["unit_gross_profit_usd"] == 1450.0
    assert econ["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert os_res["research_verification"]["university_kernels_verified"] is True
    assert os_res["trillion_compounding_model"]["model_classification"] == "THEORETICAL_TARGET_MODEL_ONLY"
    assert os_res["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert portable["byte_count"] >= 12_000

    print(
        json.dumps(
            {
                "skill": "trillion-business-corpus",
                "status": "VERIFIED",
                "paperwork_docs": os_res["paperwork_audit"]["global_docs_count"],
                "research_papers": os_res["research_verification"]["papers_indexed_count"],
                "markets_priced": os_res["markets_overview"]["markets_priced_count"],
                "avg_gross_margin_pct": os_res["markets_overview"]["avg_gross_margin_pct"],
                "portable_prompt_bytes": portable["byte_count"],
                "hitl_gate": os_res["security_governor"]["status"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
