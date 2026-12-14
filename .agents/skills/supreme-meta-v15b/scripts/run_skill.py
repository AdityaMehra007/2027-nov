"""Executable verification script for Skill #38: supreme-meta-v15b (PROJECT OMEGA V15B)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))


def main() -> None:
    from omniverse.supreme_meta_v15b.engine import SupremeMetaV15BEngine
    from omniverse.supreme_meta_v15b.prompt_compiler import (
        compile_portable_v15b_prompt,
    )

    eng = SupremeMetaV15BEngine(repo_root=REPO_ROOT)
    ov = eng.get_overview()
    exec_res = eng.do_everything(target_daily_inr=5_000.0, hitl_approved=False)
    portable = compile_portable_v15b_prompt(repo_root=REPO_ROOT)

    assert ov["totals"]["crown_lineages_count"] == 15
    assert exec_res["divisions_passed_count"] == 12
    assert exec_res["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert exec_res["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert portable["byte_count"] >= 18_000

    print(
        json.dumps(
            {
                "skill": "supreme-meta-v15b",
                "status": "VERIFIED",
                "crown_lineages_count": ov["totals"]["crown_lineages_count"],
                "divisions_passed_count": exec_res["divisions_passed_count"],
                "reconciled_collected_revenue_inr": exec_res["accounting"]["reconciled_collected_revenue_inr"],
                "portable_prompt_bytes": portable["byte_count"],
                "hitl_gate": exec_res["security_governor"]["status"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
