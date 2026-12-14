"""Global Market Unit Economics MK-16: Global University Labs & Technical Career OS."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-16",
    "slug": "university_deeptech_ed_cloud",
    "market_name": "Global University Labs & Technical Career OS",
    "buyer_persona": "Universities, Enterprises, Bootcamps",
    "unit_label": "Campus Tenant/mo",
    "cost_price_usd": 250.0,
    "selling_price_usd": 2000.0,
    "contribution_margin_pct": 87.5,
    "cac_usd": 2500.0,
    "ltv_usd": 36000.0,
    "ltv_to_cac_ratio": 14.4,
    "payback_months": 1.4,
    "theoretical_steady_state_units_yr": 210000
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
