"""Executable verification script for Skill #37: daily-incomes-outcomes (PROJECT OMEGA V14B)."""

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
    from omniverse.daily_treasury_outcomes.engine import DailyTreasuryOutcomesEngine
    from omniverse.daily_treasury_outcomes.prompt_compiler import (
        compile_standalone_portable_incomes_outcomes_prompt,
    )

    eng = DailyTreasuryOutcomesEngine(repo_root=REPO_ROOT)
    ov = eng.get_overview()
    plan = eng.build_daily_money_execution_plan(target_daily_inr=5_000.0, hitl_approved=False)
    with tempfile.TemporaryDirectory() as tmp:
        cycle = eng.run_daily_operating_cycle(
            target_daily_inr=5_000.0,
            hitl_approved=False,
            ledger_db_path=Path(tmp) / "skill_cycle.db",
        )
    portable = compile_standalone_portable_incomes_outcomes_prompt(repo_root=REPO_ROOT)

    assert ov["totals"]["incomes_evolution_count"] == 18
    assert ov["totals"]["outcomes_matrix_count"] == 18
    assert ov["totals"]["global_money_mechanisms_count"] == 74
    assert ov["totals"]["zero_speculative_guarantees"] is True
    assert cycle["accounting"]["real_settled_revenue_inr"] == 0.0
    assert cycle["sandbox_verification"]["sandbox_net_inr"] > 0.0
    assert plan["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert portable["byte_count"] >= 12_000

    print(
        json.dumps(
            {
                "skill": "daily-incomes-outcomes",
                "status": "VERIFIED",
                "incomes_evolution_count": ov["totals"]["incomes_evolution_count"],
                "outcomes_matrix_count": ov["totals"]["outcomes_matrix_count"],
                "global_money_mechanisms_count": ov["totals"]["global_money_mechanisms_count"],
                "real_settled_revenue_inr": cycle["accounting"]["real_settled_revenue_inr"],
                "sandbox_net_inr": cycle["sandbox_verification"]["sandbox_net_inr"],
                "portable_prompt_bytes": portable["byte_count"],
                "hitl_gate": plan["security_governor"]["status"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
