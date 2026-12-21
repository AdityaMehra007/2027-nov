"""Educational Risk & Fee-Drag Simulator for INV-03: Agricultural Farmland, Timberland & Productive Land (PAST)."""

from __future__ import annotations

import json
import sys

ASSET_SPEC = {
    "asset_id": "INV-03",
    "era": "PAST",
    "asset_class": "LAND_AND_FARMLAND",
    "name": "Agricultural Farmland, Timberland & Productive Land",
    "india_global_rails": "Direct freehold deeds, timberland REITs, long-term crop leases",
    "liquidity_horizon": "Months to Years (Illiquid)",
    "primary_yield_driver": "Biological/harvest cash rent plus multi-decade scarcity appreciation",
    "historical_vol_band_pct": "6% - 12% (appraisal-smoothed)",
    "max_drawdown_risk_pct": "30%",
    "tax_treatment_note": "Title/stamp-duty transaction friction & agricultural vs non-agri regional tax rules",
    "speculative_guarantee": false,
    "script_slug": "farmland_timberland_real_assets"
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
        "asset_id": "INV-03",
        "script_slug": "farmland_timberland_real_assets",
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
