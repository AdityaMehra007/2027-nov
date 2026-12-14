"""Executable Unit-Economics & Outcome Simulator for IN-07: Cross-Border B2B SaaS & Enterprise Annual Retainers (PRESENT)."""

from __future__ import annotations

import json
import sys

ARCHETYPE = {
    "archetype_id": "IN-07",
    "era": "PRESENT",
    "era_window": "2010 - 2026+",
    "title": "Cross-Border B2B SaaS & Enterprise Annual Retainers",
    "settlement_rail": "Stripe, Wise, RazorpayX FX, 0% GST Export LUT wires",
    "value_exchanged": "Automated workflow reliability & compliance uptime for SMB/Enterprise",
    "unit_economics_lever": "Near-zero marginal replication cost + Net Dollar Retention > 105%",
    "working_capital_cycle_days": 7,
    "typical_gross_margin_band_pct": "78% - 92%",
    "automation_readiness_pct": 88,
    "daily_repeatability_score": 95,
    "speculative_guarantee": false,
    "script_slug": "cross_border_b2b_saas"
}


def simulate_daily_target(*, target_daily_net_inr: float = 5000.0, gross_margin_pct: float = 75.0) -> dict:
    """Compute required daily gross billings and working-capital buffer strictly in SANDBOX mode."""
    if target_daily_net_inr <= 0.0:
        raise ValueError("target_daily_net_inr must be strictly positive")
    margin = max(0.05, min(0.98, gross_margin_pct / 100.0))
    required_daily_gross = round(target_daily_net_inr / margin, 2)
    wc_buffer_inr = round(required_daily_gross * 7, 2)
    return {
        "archetype_id": "IN-07",
        "script_slug": "cross_border_b2b_saas",
        "era": "PRESENT",
        "mode": "SANDBOX_SIMULATION",
        "real_settled_revenue_inr": 0.0,
        "target_daily_net_inr": round(target_daily_net_inr, 2),
        "required_daily_gross_inr": required_daily_gross,
        "working_capital_cycle_days": 7,
        "working_capital_buffer_inr": wc_buffer_inr,
        "automation_readiness_pct": 88,
        "speculative_guarantee": False,
    }


if __name__ == "__main__":
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
    print(json.dumps(simulate_daily_target(target_daily_net_inr=target), indent=2))
