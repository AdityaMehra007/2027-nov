"""Educational Risk & Fee-Drag Simulator for INV-14: Bootstrapped Cashflowing Micro-SaaS & Digital Asset Ownership (PRESENT)."""

from __future__ import annotations

import json
import sys

ASSET_SPEC = {
    "asset_id": "INV-14",
    "era": "PRESENT",
    "asset_class": "PROFITABLE_MICRO_SAAS_ACQUISITIONS",
    "name": "Bootstrapped Cashflowing Micro-SaaS & Digital Asset Ownership",
    "india_global_rails": "Direct APA/equity buyout of audited Stripe-verified SaaS at 3x-5x SDE",
    "liquidity_horizon": "12 to 48+ months (Operated Equity)",
    "primary_yield_driver": "20%+ unlevered FCF yield expanded via engineering/pricing automation",
    "historical_vol_band_pct": "22% - 40% (concentration risk)",
    "max_drawdown_risk_pct": "80% if platform API or churn spikes",
    "tax_treatment_note": "Operating entity corporate tax (115BAA) or founder share capital-gains planning",
    "speculative_guarantee": false,
    "script_slug": "bootstrapped_micro_saas_acquisitions"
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
        "asset_id": "INV-14",
        "script_slug": "bootstrapped_micro_saas_acquisitions",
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
