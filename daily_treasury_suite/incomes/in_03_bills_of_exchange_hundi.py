"""Executable Unit-Economics & Outcome Simulator for IN-03: Hundi & Venetian Bills of Exchange Trade Finance (PAST)."""

from __future__ import annotations

import json
import sys

ARCHETYPE = {
    "archetype_id": "IN-03",
    "era": "PAST",
    "era_window": "1100 CE - 1750 CE",
    "title": "Hundi & Venetian Bills of Exchange Trade Finance",
    "settlement_rail": "Cross-border promissory bills, banker-house clearing",
    "value_exchanged": "Safe long-distance capital settlement & cargo underwriting",
    "unit_economics_lever": "Spread across spatial liquidity shortages minus default risk",
    "working_capital_cycle_days": 75,
    "typical_gross_margin_band_pct": "20% - 40%",
    "automation_readiness_pct": 20,
    "daily_repeatability_score": 55,
    "speculative_guarantee": false,
    "script_slug": "bills_of_exchange_hundi"
}


def simulate_daily_target(*, target_daily_net_inr: float = 5000.0, gross_margin_pct: float = 75.0) -> dict:
    """Compute required daily gross billings and working-capital buffer strictly in SANDBOX mode."""
    if target_daily_net_inr <= 0.0:
        raise ValueError("target_daily_net_inr must be strictly positive")
    margin = max(0.05, min(0.98, gross_margin_pct / 100.0))
    required_daily_gross = round(target_daily_net_inr / margin, 2)
    wc_buffer_inr = round(required_daily_gross * 75, 2)
    return {
        "archetype_id": "IN-03",
        "script_slug": "bills_of_exchange_hundi",
        "era": "PAST",
        "mode": "SANDBOX_SIMULATION",
        "real_settled_revenue_inr": 0.0,
        "target_daily_net_inr": round(target_daily_net_inr, 2),
        "required_daily_gross_inr": required_daily_gross,
        "working_capital_cycle_days": 75,
        "working_capital_buffer_inr": wc_buffer_inr,
        "automation_readiness_pct": 20,
        "speculative_guarantee": False,
    }


if __name__ == "__main__":
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
    print(json.dumps(simulate_daily_target(target_daily_net_inr=target), indent=2))
