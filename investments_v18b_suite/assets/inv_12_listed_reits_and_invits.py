"""Educational Risk & Fee-Drag Simulator for INV-12: Listed Commercial REITs & Power/Highway InvITs (PRESENT)."""

from __future__ import annotations

import json
import sys

ASSET_SPEC = {
    "asset_id": "INV-12",
    "era": "PRESENT",
    "asset_class": "REITS_AND_INVITS",
    "name": "Listed Commercial REITs & Power/Highway InvITs",
    "india_global_rails": "NSE-listed Grade-A Office REITs & Grid/Road InvITs, US REITs",
    "liquidity_horizon": "T+1 exchange liquidity",
    "primary_yield_driver": "Quarterly contractual lease/toll cash distributions + inflation-indexed escalations",
    "historical_vol_band_pct": "11% - 18%",
    "max_drawdown_risk_pct": "35%",
    "tax_treatment_note": "Mixed dividend/interest/amortization taxation per SEBI InvIT/REIT pass-through breakup",
    "speculative_guarantee": false,
    "script_slug": "listed_reits_and_invits"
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
        "asset_id": "INV-12",
        "script_slug": "listed_reits_and_invits",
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
