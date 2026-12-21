"""Educational Risk & Fee-Drag Simulator for INV-15: Early-Stage Deep-Tech Venture & Angel Syndicates (PRESENT)."""

from __future__ import annotations

import json
import sys

ASSET_SPEC = {
    "asset_id": "INV-15",
    "era": "PRESENT",
    "asset_class": "SEED_VENTURE_POWER_LAW",
    "name": "Early-Stage Deep-Tech Venture & Angel Syndicates",
    "india_global_rails": "SEBI AIF Cat-I / Angel Funds, YC/US SAFE notes (Accredited/FEMA-compliant)",
    "liquidity_horizon": "7 to 12 years (Highly Illiquid)",
    "primary_yield_driver": "Extreme power-law outliers offsetting 70%+ binary startup mortality",
    "historical_vol_band_pct": "45% - 80%+",
    "max_drawdown_risk_pct": "100% per individual position",
    "tax_treatment_note": "Unlisted equity 24-month LTCG rules & FEMA ODI compliance for cross-border checks",
    "speculative_guarantee": false,
    "script_slug": "seed_venture_power_law"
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
        "asset_id": "INV-15",
        "script_slug": "seed_venture_power_law",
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
