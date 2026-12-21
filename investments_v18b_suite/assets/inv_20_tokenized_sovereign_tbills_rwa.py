"""Educational Risk & Fee-Drag Simulator for INV-20: Audited Tokenized US T-Bills & Regulated On-Chain Money Markets (FUTURE)."""

from __future__ import annotations

import json
import sys

ASSET_SPEC = {
    "asset_id": "INV-20",
    "era": "FUTURE",
    "asset_class": "TOKENIZED_TBILLS_AND_RWA",
    "name": "Audited Tokenized US T-Bills & Regulated On-Chain Money Markets",
    "india_global_rails": "Qualified-custody 100%-T-Bill-backed RWA funds with daily Proof-of-Reserves",
    "liquidity_horizon": "T+0 to T+1",
    "primary_yield_driver": "Programmable settlement efficiency atop short-term US Treasury yield",
    "historical_vol_band_pct": "0.5% - 1.5%",
    "max_drawdown_risk_pct": "Smart-contract & regulatory compliance risk \u2014 limit to verified audited issuers",
    "tax_treatment_note": "Check strict VDA/foreign asset disclosure laws before ANY domestic participation",
    "speculative_guarantee": false,
    "script_slug": "tokenized_sovereign_tbills_rwa"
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
        "asset_id": "INV-20",
        "script_slug": "tokenized_sovereign_tbills_rwa",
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
