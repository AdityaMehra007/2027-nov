"""Executable Unit-Economics & Outcome Simulator for IN-16: Real-Time e-Invoice Verification & Instant Working-Capital Clearing (FUTURE)."""

from __future__ import annotations

import json
import sys

ARCHETYPE = {
    "archetype_id": "IN-16",
    "era": "FUTURE",
    "era_window": "2026 - 2033+",
    "title": "Real-Time e-Invoice Verification & Instant Working-Capital Clearing",
    "settlement_rail": "OCEN / TReDS / Account Aggregator verified B2B settlement",
    "value_exchanged": "Converting 60-day SME receivables into same-day audited liquidity",
    "unit_economics_lever": "Software verification fee per settled B2B invoice without balance-sheet risk",
    "working_capital_cycle_days": 2,
    "typical_gross_margin_band_pct": "70% - 86%",
    "automation_readiness_pct": 88,
    "daily_repeatability_score": 87,
    "speculative_guarantee": false,
    "script_slug": "realtime_einvoice_clearing"
}


def simulate_daily_target(*, target_daily_net_inr: float = 5000.0, gross_margin_pct: float = 75.0) -> dict:
    """Compute required daily gross billings and working-capital buffer strictly in SANDBOX mode."""
    if target_daily_net_inr <= 0.0:
        raise ValueError("target_daily_net_inr must be strictly positive")
    margin = max(0.05, min(0.98, gross_margin_pct / 100.0))
    required_daily_gross = round(target_daily_net_inr / margin, 2)
    wc_buffer_inr = round(required_daily_gross * 2, 2)
    return {
        "archetype_id": "IN-16",
        "script_slug": "realtime_einvoice_clearing",
        "era": "FUTURE",
        "mode": "SANDBOX_SIMULATION",
        "real_settled_revenue_inr": 0.0,
        "target_daily_net_inr": round(target_daily_net_inr, 2),
        "required_daily_gross_inr": required_daily_gross,
        "working_capital_cycle_days": 2,
        "working_capital_buffer_inr": wc_buffer_inr,
        "automation_readiness_pct": 88,
        "speculative_guarantee": False,
    }


if __name__ == "__main__":
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
    print(json.dumps(simulate_daily_target(target_daily_net_inr=target), indent=2))
