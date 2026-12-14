"""Executable Unit-Economics & Outcome Simulator for IN-09: Remote Dollarized Principal Engineering & Fractional Leadership (PRESENT)."""

from __future__ import annotations

import json
import sys

ARCHETYPE = {
    "archetype_id": "IN-09",
    "era": "PRESENT",
    "era_window": "2020 - 2026+",
    "title": "Remote Dollarized Principal Engineering & Fractional Leadership",
    "settlement_rail": "Deel, Remote.com, direct SWIFT/LRS compliant retainers",
    "value_exchanged": "Executive architecture, reliability, and shipping velocity",
    "unit_economics_lever": "High deterministic base cashflow funding proprietary IP",
    "working_capital_cycle_days": 15,
    "typical_gross_margin_band_pct": "85% - 96%",
    "automation_readiness_pct": 40,
    "daily_repeatability_score": 92,
    "speculative_guarantee": false,
    "script_slug": "remote_dollarized_engineering"
}


def simulate_daily_target(*, target_daily_net_inr: float = 5000.0, gross_margin_pct: float = 75.0) -> dict:
    """Compute required daily gross billings and working-capital buffer strictly in SANDBOX mode."""
    if target_daily_net_inr <= 0.0:
        raise ValueError("target_daily_net_inr must be strictly positive")
    margin = max(0.05, min(0.98, gross_margin_pct / 100.0))
    required_daily_gross = round(target_daily_net_inr / margin, 2)
    wc_buffer_inr = round(required_daily_gross * 15, 2)
    return {
        "archetype_id": "IN-09",
        "script_slug": "remote_dollarized_engineering",
        "era": "PRESENT",
        "mode": "SANDBOX_SIMULATION",
        "real_settled_revenue_inr": 0.0,
        "target_daily_net_inr": round(target_daily_net_inr, 2),
        "required_daily_gross_inr": required_daily_gross,
        "working_capital_cycle_days": 15,
        "working_capital_buffer_inr": wc_buffer_inr,
        "automation_readiness_pct": 40,
        "speculative_guarantee": False,
    }


if __name__ == "__main__":
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
    print(json.dumps(simulate_daily_target(target_daily_net_inr=target), indent=2))
