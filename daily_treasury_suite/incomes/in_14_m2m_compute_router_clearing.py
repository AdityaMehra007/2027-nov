"""Executable Unit-Economics & Outcome Simulator for IN-14: Machine-to-Machine Compute, Model Routing & Latency Clearing (FUTURE)."""

from __future__ import annotations

import json
import sys

ARCHETYPE = {
    "archetype_id": "IN-14",
    "era": "FUTURE",
    "era_window": "2026 - 2035+",
    "title": "Machine-to-Machine Compute, Model Routing & Latency Clearing",
    "settlement_rail": "Sub-cent metered HTTP/L402/enterprise credit escrow",
    "value_exchanged": "Cheapest SLA-compliant LLM routing across local/cloud tiers",
    "unit_economics_lever": "Automated gross-margin floor via OmniRoute tier arbitrage",
    "working_capital_cycle_days": 3,
    "typical_gross_margin_band_pct": "55% - 80%",
    "automation_readiness_pct": 96,
    "daily_repeatability_score": 91,
    "speculative_guarantee": false,
    "script_slug": "m2m_compute_router_clearing"
}


def simulate_daily_target(*, target_daily_net_inr: float = 5000.0, gross_margin_pct: float = 75.0) -> dict:
    """Compute required daily gross billings and working-capital buffer strictly in SANDBOX mode."""
    if target_daily_net_inr <= 0.0:
        raise ValueError("target_daily_net_inr must be strictly positive")
    margin = max(0.05, min(0.98, gross_margin_pct / 100.0))
    required_daily_gross = round(target_daily_net_inr / margin, 2)
    wc_buffer_inr = round(required_daily_gross * 3, 2)
    return {
        "archetype_id": "IN-14",
        "script_slug": "m2m_compute_router_clearing",
        "era": "FUTURE",
        "mode": "SANDBOX_SIMULATION",
        "real_settled_revenue_inr": 0.0,
        "target_daily_net_inr": round(target_daily_net_inr, 2),
        "required_daily_gross_inr": required_daily_gross,
        "working_capital_cycle_days": 3,
        "working_capital_buffer_inr": wc_buffer_inr,
        "automation_readiness_pct": 96,
        "speculative_guarantee": False,
    }


if __name__ == "__main__":
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
    print(json.dumps(simulate_daily_target(target_daily_net_inr=target), indent=2))
