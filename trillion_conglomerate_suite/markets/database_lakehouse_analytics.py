"""Global Market Unit Economics MK-05: Real-Time Lakehouse, WAL & Verified SQL BI."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-05",
    "slug": "database_lakehouse_analytics",
    "market_name": "Real-Time Lakehouse, WAL & Verified SQL BI",
    "buyer_persona": "Data Platform & Analytics Leads",
    "unit_label": "Workspace/mo",
    "cost_price_usd": 450.0,
    "selling_price_usd": 3000.0,
    "contribution_margin_pct": 85.0,
    "cac_usd": 4000.0,
    "ltv_usd": 51000.0,
    "ltv_to_cac_ratio": 12.75,
    "payback_months": 1.6,
    "theoretical_steady_state_units_yr": 160000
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
