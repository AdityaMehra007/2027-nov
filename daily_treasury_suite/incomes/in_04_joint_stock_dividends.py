"""Executable Unit-Economics & Outcome Simulator for IN-04: Joint-Stock Equity & Industrial Dividend Pooling (PAST)."""

from __future__ import annotations

import json
import sys

ARCHETYPE = {
    "archetype_id": "IN-04",
    "era": "PAST",
    "era_window": "1602 CE - 1900 CE",
    "title": "Joint-Stock Equity & Industrial Dividend Pooling",
    "settlement_rail": "Ledger share transfers & bank clearing drafts",
    "value_exchanged": "Pooled high-capex risk sharing & residual cashflow rights",
    "unit_economics_lever": "Compound capital scale plus secondary-market liquidity",
    "working_capital_cycle_days": 90,
    "typical_gross_margin_band_pct": "12% - 28%",
    "automation_readiness_pct": 35,
    "daily_repeatability_score": 60,
    "speculative_guarantee": false,
    "script_slug": "joint_stock_dividends"
}


def simulate_daily_target(*, target_daily_net_inr: float = 5000.0, gross_margin_pct: float = 75.0) -> dict:
    """Compute required daily gross billings and working-capital buffer strictly in SANDBOX mode."""
    if target_daily_net_inr <= 0.0:
        raise ValueError("target_daily_net_inr must be strictly positive")
    margin = max(0.05, min(0.98, gross_margin_pct / 100.0))
    required_daily_gross = round(target_daily_net_inr / margin, 2)
    wc_buffer_inr = round(required_daily_gross * 90, 2)
    return {
        "archetype_id": "IN-04",
        "script_slug": "joint_stock_dividends",
        "era": "PAST",
        "mode": "SANDBOX_SIMULATION",
        "real_settled_revenue_inr": 0.0,
        "target_daily_net_inr": round(target_daily_net_inr, 2),
        "required_daily_gross_inr": required_daily_gross,
        "working_capital_cycle_days": 90,
        "working_capital_buffer_inr": wc_buffer_inr,
        "automation_readiness_pct": 35,
        "speculative_guarantee": False,
    }


if __name__ == "__main__":
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
    print(json.dumps(simulate_daily_target(target_daily_net_inr=target), indent=2))
