"""Executable verification script for Skill #39: perpetual-365-layers (PROJECT OMEGA V16B)."""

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
    from omniverse.perpetual_365.engine import Perpetual365Engine
    from omniverse.perpetual_365.prompt_compiler import (
        compile_portable_v16b_perpetual_prompt,
    )

    eng = Perpetual365Engine(repo_root=REPO_ROOT)
    ov = eng.get_overview()
    with tempfile.TemporaryDirectory() as tmp:
        sim = eng.simulate_365_day_endurance(days=365, db_path=Path(tmp) / "skill_365.db", hitl_approved=False)
    portable = compile_portable_v16b_perpetual_prompt(repo_root=REPO_ROOT)

    assert ov["totals"]["layers_count"] == 12
    assert ov["totals"]["cadences_count"] == 7
    assert ov["totals"]["infra_templates_count"] == 4
    assert sim["days_simulated"] == 365
    assert sim["dlq_unresolved"] == 0
    assert sim["hash_chain_intact"] is True
    assert sim["accounting"]["real_settled_revenue_inr"] == 0.0
    assert sim["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert portable["byte_count"] >= 14_000

    print(
        json.dumps(
            {
                "skill": "perpetual-365-layers",
                "status": "VERIFIED",
                "layers_count": ov["totals"]["layers_count"],
                "cadences_count": ov["totals"]["cadences_count"],
                "days_simulated": sim["days_simulated"],
                "dlq_unresolved": sim["dlq_unresolved"],
                "hash_chain_intact": sim["hash_chain_intact"],
                "real_settled_revenue_inr": sim["accounting"]["real_settled_revenue_inr"],
                "portable_prompt_bytes": portable["byte_count"],
                "hitl_gate": sim["security_governor"]["status"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
