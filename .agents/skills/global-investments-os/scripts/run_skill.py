"""Executable verification script for Skill #41: global-investments-os (PROJECT OMEGA V18B)."""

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
    from omniverse.investments_v18b.engine import InvestmentsV18BEngine
    from omniverse.investments_v18b.prompt_compiler import (
        compile_portable_v18b_investments_prompt,
    )

    eng = InvestmentsV18BEngine(repo_root=REPO_ROOT)
    ov = eng.get_overview()
    plan = eng.analyze_asset_allocation(
        investable_capital_inr=1_200_000.0,
        horizon_years=15,
        risk_profile="BALANCED",
        monthly_contribution_inr=25_000.0,
        hitl_approved=False,
    )
    with tempfile.TemporaryDirectory() as tmp:
        reb = eng.execute_paper_portfolio_rebalance(
            capital_inr=1_000_000.0,
            risk_profile="GROWTH",
            db_path=Path(tmp) / "skill_reb.db",
            hitl_approved=False,
        )
    portable = compile_portable_v18b_investments_prompt(repo_root=REPO_ROOT)

    assert ov["totals"]["asset_classes_count"] == 24
    assert ov["totals"]["strategies_count"] == 16
    assert ov["totals"]["risk_models_count"] == 12
    assert plan["fiduciary_guard"]["guaranteed_returns_offered"] is False
    assert reb["mode"] == "PAPER_SIMULATION"
    assert reb["hash_chain_intact"] is True
    assert reb["accounting"]["real_settled_revenue_inr"] == 0.0
    assert reb["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert portable["byte_count"] >= 16_000

    print(
        json.dumps(
            {
                "skill": "global-investments-os",
                "status": "VERIFIED",
                "asset_classes_count": ov["totals"]["asset_classes_count"],
                "strategies_count": ov["totals"]["strategies_count"],
                "risk_models_count": ov["totals"]["risk_models_count"],
                "var_99_pct": plan["quant_telemetry"]["var_99_pct"],
                "paper_rebalance_hash_chain": reb["hash_chain_intact"],
                "real_settled_revenue_inr": reb["accounting"]["real_settled_revenue_inr"],
                "portable_prompt_bytes": portable["byte_count"],
                "hitl_gate": reb["security_governor"]["status"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
