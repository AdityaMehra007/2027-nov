"""Executable Unit-Economics & Outcome Simulator for IN-08: Productized AI Engineering & Cloud Cost-Audit Sprints (PRESENT)."""

from __future__ import annotations

import json
import sys

ARCHETYPE = {
    "archetype_id": "IN-08",
    "era": "PRESENT",
    "era_window": "2020 - 2026+",
    "title": "Productized AI Engineering & Cloud Cost-Audit Sprints",
    "settlement_rail": "USD/EUR milestone invoices, Section 44ADA digital receipts",
    "value_exchanged": "Verified cloud/latency savings & shipped production systems",
    "unit_economics_lever": "Reusable templates + Bengaluru cost base billing global value",
    "working_capital_cycle_days": 14,
    "typical_gross_margin_band_pct": "70% - 88%",
    "automation_readiness_pct": 75,
    "daily_repeatability_score": 82,
    "speculative_guarantee": false,
    "script_slug": "productized_engineering_sprints"
}


def simulate_daily_target(*, target_daily_net_inr: float = 5000.0, gross_margin_pct: float = 75.0) -> dict:
    """Compute required daily gross billings and working-capital buffer strictly in SANDBOX mode."""
    if target_daily_net_inr <= 0.0:
        raise ValueError("target_daily_net_inr must be strictly positive")
    margin = max(0.05, min(0.98, gross_margin_pct / 100.0))
    required_daily_gross = round(target_daily_net_inr / margin, 2)
    wc_buffer_inr = round(required_daily_gross * 14, 2)
    return {
        "archetype_id": "IN-08",
        "script_slug": "productized_engineering_sprints",
        "era": "PRESENT",
        "mode": "SANDBOX_SIMULATION",
        "real_settled_revenue_inr": 0.0,
        "target_daily_net_inr": round(target_daily_net_inr, 2),
        "required_daily_gross_inr": required_daily_gross,
        "working_capital_cycle_days": 14,
        "working_capital_buffer_inr": wc_buffer_inr,
        "automation_readiness_pct": 75,
        "speculative_guarantee": False,
    }


if __name__ == "__main__":
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
    print(json.dumps(simulate_daily_target(target_daily_net_inr=target), indent=2))
