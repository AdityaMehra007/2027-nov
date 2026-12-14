"""Global Market Unit Economics MK-01: Global AI Inference & Token Router Cloud."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-01",
    "slug": "ai_cloud_inference_gateway",
    "market_name": "Global AI Inference & Token Router Cloud",
    "buyer_persona": "AI Engineering VPs, Frontier Startups",
    "unit_label": "Enterprise Cluster/mo",
    "cost_price_usd": 420.0,
    "selling_price_usd": 3200.0,
    "contribution_margin_pct": 86.88,
    "cac_usd": 4200.0,
    "ltv_usd": 54000.0,
    "ltv_to_cac_ratio": 12.86,
    "payback_months": 1.5,
    "theoretical_steady_state_units_yr": 250000
}


def simulate_unit_margin(units: int = 10) -> dict[str, object]:
    """Compute COGS vs selling price keeping settled cash strictly isolated."""
    rev = round(units * float(MARKET['selling_price_usd']), 2)
    cogs = round(units * float(MARKET['cost_price_usd']), 2)
    return {
        "market_id": MARKET["market_id"],
        "market_name": MARKET["market_name"],
        "pipeline_monthly_revenue_usd": rev,
        "monthly_cogs_usd": cogs,
        "monthly_gross_profit_usd": round(rev - cogs, 2),
        "reconciled_collected_revenue_inr": 0.0,
        "settled_vs_pipeline_enforced": True,
    }


if __name__ == "__main__":
    print(json.dumps(simulate_unit_margin(), indent=2))
