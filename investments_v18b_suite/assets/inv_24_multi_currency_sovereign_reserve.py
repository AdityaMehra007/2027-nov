"""Educational Risk & Fee-Drag Simulator for INV-24: Hard-Currency Basket (USD/CHF/SGD/AED/INR) PPP Arbitrage Treasury (FUTURE)."""

from __future__ import annotations

import json
import sys

ASSET_SPEC = {
    "asset_id": "INV-24",
    "era": "FUTURE",
    "asset_class": "MULTI_CURRENCY_SOVEREIGN_RESERVE",
    "name": "Hard-Currency Basket (USD/CHF/SGD/AED/INR) PPP Arbitrage Treasury",
    "india_global_rails": "LRS foreign bank/IFSC Gift City multi-currency accounts & short T-Bills",
    "liquidity_horizon": "T+1 FX wire",
    "primary_yield_driver": "Insulating purchasing power against single-currency depreciation (2-4%/yr historical INR/USD drift)",
    "historical_vol_band_pct": "4% - 9% vs INR",
    "max_drawdown_risk_pct": "FX mean-reversion cycles",
    "tax_treatment_note": "FEMA / LRS limits ($250k/yr India resident) & Schedule FA mandatory reporting",
    "speculative_guarantee": false,
    "script_slug": "multi_currency_sovereign_reserve"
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
        "asset_id": "INV-24",
        "script_slug": "multi_currency_sovereign_reserve",
        "era": "FUTURE",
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
