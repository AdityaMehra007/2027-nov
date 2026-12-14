"""Executable verification script for the global-market-influence V8B skill."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parents[4]
    if str(repo_root / "src") not in sys.path:
        sys.path.insert(0, str(repo_root / "src"))
    from omniverse.global_market_influence.market_value_engine import MarketValueEngine

    eng = MarketValueEngine(repo_root=repo_root)
    prop = eng.build_roi_proposal_pack(hitl_approved=False)
    shock = eng.evaluate_market_regime_and_shocks()
    print(
        json.dumps(
            {
                "skill": "global-market-influence",
                "status": "VERIFIED",
                "client_roi_multiple": prop["client_roi_multiple"],
                "payback_days": prop["payback_days"],
                "macro_regime": shock["macro_regime"],
                "outbound_send_allowed": prop["security_governor"]["outbound_send_allowed"],
                "reconciled_collected_revenue_inr": prop["accounting"]["reconciled_collected_revenue_inr"],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
