"""Educational Risk & Fee-Drag Simulator for INV-05: Discounted Commercial Paper & Trade Bills (PAST)."""

from __future__ import annotations

import json
import sys

ASSET_SPEC = {
    "asset_id": "INV-05",
    "era": "PAST",
    "asset_class": "COMMERCIAL_TRADE_CREDIT",
    "name": "Discounted Commercial Paper & Trade Bills",
    "india_global_rails": "Regulated short-term T-Bills, commercial paper funds, AA-rated paper",
    "liquidity_horizon": "7 to 90 days",
    "primary_yield_driver": "Short-duration working-capital spread over risk-free overnight rate",
    "historical_vol_band_pct": "1% - 3%",
    "max_drawdown_risk_pct": "Default tail on uncollateralized issuers",
    "tax_treatment_note": "Debt instrument taxation at applicable slab rates",
    "speculative_guarantee": false,
    "script_slug": "commercial_paper_trade_bills"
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
        "asset_id": "INV-05",
        "script_slug": "commercial_paper_trade_bills",
        "era": "PAST",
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
