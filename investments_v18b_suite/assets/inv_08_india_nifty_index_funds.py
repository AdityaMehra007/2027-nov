"""Educational Risk & Fee-Drag Simulator for INV-08: Broad India Market Index Funds (Nifty 50 / Nifty 500) (PRESENT)."""

from __future__ import annotations

import json
import sys

ASSET_SPEC = {
    "asset_id": "INV-08",
    "era": "PRESENT",
    "asset_class": "INDIA_INDEX_EQUITIES",
    "name": "Broad India Market Index Funds (Nifty 50 / Nifty 500)",
    "india_global_rails": "Direct-plan zero-commission Index MFs & NSE ETFs (TER <= 0.25%)",
    "liquidity_horizon": "T+1 to T+2",
    "primary_yield_driver": "Nominal GDP + corporate ROE compounding across India formalization",
    "historical_vol_band_pct": "15% - 21%",
    "max_drawdown_risk_pct": "55% (2008 / 2020 systemic shocks)",
    "tax_treatment_note": "India listed equity STCG (<12m) / LTCG (>12m) with annual exemption threshold",
    "speculative_guarantee": false,
    "script_slug": "india_nifty_index_funds"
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
        "asset_id": "INV-08",
        "script_slug": "india_nifty_index_funds",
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
