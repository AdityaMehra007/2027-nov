"""Global Market Unit Economics MK-07: AI Microgrid, Tokamak & Energy Dispatch SaaS."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-07",
    "slug": "clean_grid_energy_dispatch",
    "market_name": "AI Microgrid, Tokamak & Energy Dispatch SaaS",
    "buyer_persona": "Utilities, Solar/Storage IPPs, Data Centers",
    "unit_label": "Substation Pod/mo",
    "cost_price_usd": 700.0,
    "selling_price_usd": 4500.0,
    "contribution_margin_pct": 84.44,
    "cac_usd": 7500.0,
    "ltv_usd": 90000.0,
    "ltv_to_cac_ratio": 12.0,
    "payback_months": 2.0,
    "theoretical_steady_state_units_yr": 90000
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
