"""Executable Unit-Economics & Outcome Simulator for IN-10: India DPI Micro-Commerce & Recurring Mandate Rail (PRESENT)."""

from __future__ import annotations

import json
import sys

ARCHETYPE = {
    "archetype_id": "IN-10",
    "era": "PRESENT",
    "era_window": "2018 - 2026+",
    "title": "India DPI Micro-Commerce & Recurring Mandate Rail",
    "settlement_rail": "UPI 2.0 AutoPay, ONDC open protocol, Account Aggregator",
    "value_exchanged": "Frictionless instant domestic SaaS, tools & micro-services",
    "unit_economics_lever": "Near-zero UPI MDR converting long-tail SMB volume daily",
    "working_capital_cycle_days": 1,
    "typical_gross_margin_band_pct": "60% - 85%",
    "automation_readiness_pct": 90,
    "daily_repeatability_score": 96,
    "speculative_guarantee": false,
    "script_slug": "india_dpi_upi_ondc"
}


def simulate_daily_target(*, target_daily_net_inr: float = 5000.0, gross_margin_pct: float = 75.0) -> dict:
    """Compute required daily gross billings and working-capital buffer strictly in SANDBOX mode."""
    if target_daily_net_inr <= 0.0:
        raise ValueError("target_daily_net_inr must be strictly positive")
    margin = max(0.05, min(0.98, gross_margin_pct / 100.0))
    required_daily_gross = round(target_daily_net_inr / margin, 2)
    wc_buffer_inr = round(required_daily_gross * 1, 2)
    return {
        "archetype_id": "IN-10",
        "script_slug": "india_dpi_upi_ondc",
        "era": "PRESENT",
        "mode": "SANDBOX_SIMULATION",
        "real_settled_revenue_inr": 0.0,
        "target_daily_net_inr": round(target_daily_net_inr, 2),
        "required_daily_gross_inr": required_daily_gross,
        "working_capital_cycle_days": 1,
        "working_capital_buffer_inr": wc_buffer_inr,
        "automation_readiness_pct": 90,
        "speculative_guarantee": False,
    }


if __name__ == "__main__":
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
    print(json.dumps(simulate_daily_target(target_daily_net_inr=target), indent=2))
