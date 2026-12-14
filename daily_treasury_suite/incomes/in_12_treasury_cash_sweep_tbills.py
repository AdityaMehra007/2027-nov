"""Executable Unit-Economics & Outcome Simulator for IN-12: Idle Treasury Yield Sweep (Bank Auto-Sweep & T-Bill Reserves) (PRESENT)."""

from __future__ import annotations

import json
import sys

ARCHETYPE = {
    "archetype_id": "IN-12",
    "era": "PRESENT",
    "era_window": "2015 - 2026+",
    "title": "Idle Treasury Yield Sweep (Bank Auto-Sweep & T-Bill Reserves)",
    "settlement_rail": "Regulated scheduled bank sweep, RBI Retail Direct T-Bills",
    "value_exchanged": "Inflation-offsetting liquidity reserve on genuinely settled cash",
    "unit_economics_lever": "Risk-managed yield ONLY after core operating cashflow settles",
    "working_capital_cycle_days": 1,
    "typical_gross_margin_band_pct": "95% - 99% of yield",
    "automation_readiness_pct": 85,
    "daily_repeatability_score": 90,
    "speculative_guarantee": false,
    "script_slug": "treasury_cash_sweep_tbills"
}


def simulate_daily_target(*, target_daily_net_inr: float = 5000.0, gross_margin_pct: float = 75.0) -> dict:
    """Compute required daily gross billings and working-capital buffer strictly in SANDBOX mode."""
    if target_daily_net_inr <= 0.0:
        raise ValueError("target_daily_net_inr must be strictly positive")
    margin = max(0.05, min(0.98, gross_margin_pct / 100.0))
    required_daily_gross = round(target_daily_net_inr / margin, 2)
    wc_buffer_inr = round(required_daily_gross * 1, 2)
    return {
        "archetype_id": "IN-12",
        "script_slug": "treasury_cash_sweep_tbills",
        "era": "PRESENT",
        "mode": "SANDBOX_SIMULATION",
        "real_settled_revenue_inr": 0.0,
        "target_daily_net_inr": round(target_daily_net_inr, 2),
        "required_daily_gross_inr": required_daily_gross,
        "working_capital_cycle_days": 1,
        "working_capital_buffer_inr": wc_buffer_inr,
        "automation_readiness_pct": 85,
        "speculative_guarantee": False,
    }


if __name__ == "__main__":
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
    print(json.dumps(simulate_daily_target(target_daily_net_inr=target), indent=2))
