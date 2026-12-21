"""Educational Risk & Fee-Drag Simulator for INV-22: Verified Enterprise API & Autonomous Workflow IP Licensing Pools (FUTURE)."""

from __future__ import annotations

import json
import sys

ASSET_SPEC = {
    "asset_id": "INV-22",
    "era": "FUTURE",
    "asset_class": "AGENTIC_COMPUTE_ROYALTY_POOLS",
    "name": "Verified Enterprise API & Autonomous Workflow IP Licensing Pools",
    "india_global_rails": "Metered B2B software IP SPVs & SaaS revenue-share contracts (audited telemetry)",
    "liquidity_horizon": "Quarterly distributions",
    "primary_yield_driver": "Recurring enterprise workflow savings share tied to deterministic SLAs",
    "historical_vol_band_pct": "18% - 28%",
    "max_drawdown_risk_pct": "Model commoditization requiring continuous feature moats",
    "tax_treatment_note": "Royalty / SaaS operating income under 115BAA or GST LUT 0% export",
    "speculative_guarantee": false,
    "script_slug": "agentic_workflow_ip_royalties"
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
        "asset_id": "INV-22",
        "script_slug": "agentic_workflow_ip_royalties",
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
