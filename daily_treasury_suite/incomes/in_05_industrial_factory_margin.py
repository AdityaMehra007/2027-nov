"""Executable Unit-Economics & Outcome Simulator for IN-05: Standardized Factory Throughput & Assembly Margin (PAST)."""

from __future__ import annotations

import json
import sys

ARCHETYPE = {
    "archetype_id": "IN-05",
    "era": "PAST",
    "era_window": "1780 CE - 1950 CE",
    "title": "Standardized Factory Throughput & Assembly Margin",
    "settlement_rail": "Central-bank fiat checks & double-entry commercial ledgers",
    "value_exchanged": "Interchangeable mass-produced physical goods",
    "unit_economics_lever": "Declining marginal unit cost along Wright's learning curve",
    "working_capital_cycle_days": 45,
    "typical_gross_margin_band_pct": "25% - 45%",
    "automation_readiness_pct": 45,
    "daily_repeatability_score": 75,
    "speculative_guarantee": false,
    "script_slug": "industrial_factory_margin"
}


def simulate_daily_target(*, target_daily_net_inr: float = 5000.0, gross_margin_pct: float = 75.0) -> dict:
    """Compute required daily gross billings and working-capital buffer strictly in SANDBOX mode."""
    if target_daily_net_inr <= 0.0:
        raise ValueError("target_daily_net_inr must be strictly positive")
    margin = max(0.05, min(0.98, gross_margin_pct / 100.0))
    required_daily_gross = round(target_daily_net_inr / margin, 2)
    wc_buffer_inr = round(required_daily_gross * 45, 2)
    return {
        "archetype_id": "IN-05",
        "script_slug": "industrial_factory_margin",
        "era": "PAST",
        "mode": "SANDBOX_SIMULATION",
        "real_settled_revenue_inr": 0.0,
        "target_daily_net_inr": round(target_daily_net_inr, 2),
        "required_daily_gross_inr": required_daily_gross,
        "working_capital_cycle_days": 45,
        "working_capital_buffer_inr": wc_buffer_inr,
        "automation_readiness_pct": 45,
        "speculative_guarantee": False,
    }


if __name__ == "__main__":
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
    print(json.dumps(simulate_daily_target(target_daily_net_inr=target), indent=2))
