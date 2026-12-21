"""Educational Risk & Fee-Drag Simulator for INV-13: Small-Cap Value & Profitability-Screened Factor Equities (PRESENT)."""

from __future__ import annotations

import json
import sys

ASSET_SPEC = {
    "asset_id": "INV-13",
    "era": "PRESENT",
    "asset_class": "SMALL_MID_FACTOR_EQUITIES",
    "name": "Small-Cap Value & Profitability-Screened Factor Equities",
    "india_global_rails": "Nifty Midcap 150 Quality, Avantis/DFA Small-Cap Value ETFs",
    "liquidity_horizon": "T+1 to T+2",
    "primary_yield_driver": "Size + Value + Profitability factor premia over 10+ year horizons",
    "historical_vol_band_pct": "20% - 30%",
    "max_drawdown_risk_pct": "65%",
    "tax_treatment_note": "Equity LTCG/STCG; rebalance only via new inflows to cut tax turnover",
    "speculative_guarantee": false,
    "script_slug": "small_cap_value_factor"
}


def simulate_allocation_slice(
    *,
    slice_inr: float = 100000.0,
    years: int = 10,
    assumed_real_cagr: float = 0.055,
    annual_vol: float = 0.12,
    annual_fee_drag: float = 0.0025,
) -> dict:
    """Compute educational geometric-variance-adjusted projection in PAPER_SIMULATION mode only."""
    if slice_inr <= 0.0 or years < 1:
        raise ValueError("slice_inr must be > 0 and years >= 1")
    geom_cagr = assumed_real_cagr - 0.5 * (annual_vol ** 2) - annual_fee_drag
    projected_real = round(slice_inr * ((1.0 + geom_cagr) ** years), 2)
    return {
        "asset_id": "INV-13",
        "script_slug": "small_cap_value_factor",
        "era": "PRESENT",
        "mode": "PAPER_SIMULATION",
        "educational_quant_model_only": True,
        "guaranteed_returns_offered": False,
        "real_settled_revenue_inr": 0.0,
        "principal_inr": round(slice_inr, 2),
        "years": years,
        "geometric_real_cagr_pct": round(geom_cagr * 100.0, 2),
        "projected_real_inr": projected_real,
    }


if __name__ == "__main__":
    cap = float(sys.argv[1]) if len(sys.argv) > 1 else 100000.0
    print(json.dumps(simulate_allocation_slice(slice_inr=cap), indent=2))
