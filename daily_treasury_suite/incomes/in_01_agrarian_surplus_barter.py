"""Executable Unit-Economics & Outcome Simulator for IN-01: Agrarian Surplus & Granary Commodity Settlement (PAST)."""

from __future__ import annotations

import json
import sys

ARCHETYPE = {
    "archetype_id": "IN-01",
    "era": "PAST",
    "era_window": "3000 BCE - 600 BCE",
    "title": "Agrarian Surplus & Granary Commodity Settlement",
    "settlement_rail": "Physical grain tallies, clay tablets, silver hacksilver weight",
    "value_exchanged": "Caloric surplus, textile staples, storage security",
    "unit_economics_lever": "Seed-to-yield multiplier minus spoilage & storage rent",
    "working_capital_cycle_days": 180,
    "typical_gross_margin_band_pct": "15% - 30%",
    "automation_readiness_pct": 5,
    "daily_repeatability_score": 25,
    "speculative_guarantee": false,
    "script_slug": "agrarian_surplus_barter"
}


def simulate_daily_target(*, target_daily_net_inr: float = 5000.0, gross_margin_pct: float = 75.0) -> dict:
    """Compute required daily gross billings and working-capital buffer strictly in SANDBOX mode."""
    if target_daily_net_inr <= 0.0:
        raise ValueError("target_daily_net_inr must be strictly positive")
    margin = max(0.05, min(0.98, gross_margin_pct / 100.0))
    required_daily_gross = round(target_daily_net_inr / margin, 2)
    wc_buffer_inr = round(required_daily_gross * 180, 2)
    return {
        "archetype_id": "IN-01",
        "script_slug": "agrarian_surplus_barter",
        "era": "PAST",
        "mode": "SANDBOX_SIMULATION",
        "real_settled_revenue_inr": 0.0,
        "target_daily_net_inr": round(target_daily_net_inr, 2),
        "required_daily_gross_inr": required_daily_gross,
        "working_capital_cycle_days": 180,
        "working_capital_buffer_inr": wc_buffer_inr,
        "automation_readiness_pct": 5,
        "speculative_guarantee": False,
    }


if __name__ == "__main__":
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
    print(json.dumps(simulate_daily_target(target_daily_net_inr=target), indent=2))
