"""Executable verification script for Skill #40: hacker-dev-ultimate-v17b (PROJECT OMEGA V17B)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))


def main() -> None:
    from omniverse.hacker_dev_ultimate.engine import HackerDevUltimateV17BEngine
    from omniverse.hacker_dev_ultimate.prompt_compiler import (
        compile_portable_v17b_prompt,
    )

    eng = HackerDevUltimateV17BEngine(repo_root=REPO_ROOT)
    blocked = eng.evaluate_ethical_guard("ransomware payload dropper")
    res = eng.do_everything(target_daily_inr=100_000.0, hitl_approved=False)
    portable = compile_portable_v17b_prompt(repo_root=REPO_ROOT)

    assert blocked["allowed"] is False
    assert blocked["status"] == "BLOCKED_ETHICAL_BOUNDARY"
    assert res["hyper_pillars_executed"] == 16
    assert res["hyper_pillars_passed"] == 16
    assert res["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert res["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert portable["byte_count"] >= 18_000

    print(
        json.dumps(
            {
                "skill": "hacker-dev-ultimate-v17b",
                "status": "VERIFIED",
                "ethical_guard_enforced": True,
                "hyper_pillars_passed": res["hyper_pillars_passed"],
                "repos_present": res["corpus_totals"]["repos_present"],
                "total_scanned_files": res["corpus_totals"]["total_scanned_files"],
                "reconciled_collected_revenue_inr": res["accounting"]["reconciled_collected_revenue_inr"],
                "portable_prompt_bytes": portable["byte_count"],
                "hitl_gate": res["security_governor"]["status"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
