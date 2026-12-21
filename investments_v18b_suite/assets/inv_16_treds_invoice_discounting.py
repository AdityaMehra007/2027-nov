"""Educational Risk & Fee-Drag Simulator for INV-16: Verified B2B Receivable Discounting & TReDS Senior Tranches (PRESENT)."""

from __future__ import annotations

import json
import sys

ASSET_SPEC = {
    "asset_id": "INV-16",
    "era": "PRESENT",
    "asset_class": "SME_INVOICE_FACTORING_TREDS",
    "name": "Verified B2B Receivable Discounting & TReDS Senior Tranches",
    "india_global_rails": "RBI-regulated TReDS exchanges (RXIL, M1xchange) corporate-accepted bills",
    "liquidity_horizon": "30 to 90 days",
    "primary_yield_driver": "Short-duration spread backed by AA/AAA-rated anchor corporate acceptances",
    "historical_vol_band_pct": "2% - 5%",
    "max_drawdown_risk_pct": "Default exposure on non-anchor SMEs \u2014 cap <= 5% portfolio",
    "tax_treatment_note": "Discount income taxed as ordinary business/other-sources income",
    "speculative_guarantee": false,
    "script_slug": "treds_invoice_discounting"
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
        "asset_id": "INV-16",
        "script_slug": "treds_invoice_discounting",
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
