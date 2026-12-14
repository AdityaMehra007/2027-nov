"""Global Market Unit Economics MK-19: Productized Global B2B Agency & ROI Factory."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-19",
    "slug": "cross_border_agency_growth",
    "market_name": "Productized Global B2B Agency & ROI Factory",
    "buyer_persona": "B2B Agencies, Global SMEs",
    "unit_label": "Client Pod/mo",
    "cost_price_usd": 210.0,
    "selling_price_usd": 1900.0,
    "contribution_margin_pct": 88.95,
    "cac_usd": 2200.0,
    "ltv_usd": 34200.0,
    "ltv_to_cac_ratio": 15.55,
    "payback_months": 1.3,
    "theoretical_steady_state_units_yr": 280000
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
