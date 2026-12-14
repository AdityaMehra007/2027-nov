"""Global Market Unit Economics MK-06: Cloud FinOps, FX/LUT & CFO Treasury Copilot."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-06",
    "slug": "cloud_finops_treasury_copilot",
    "market_name": "Cloud FinOps, FX/LUT & CFO Treasury Copilot",
    "buyer_persona": "CFOs, Global Export SaaS Founders",
    "unit_label": "Finance Seat/mo",
    "cost_price_usd": 220.0,
    "selling_price_usd": 2400.0,
    "contribution_margin_pct": 90.83,
    "cac_usd": 2800.0,
    "ltv_usd": 43200.0,
    "ltv_to_cac_ratio": 15.43,
    "payback_months": 1.3,
    "theoretical_steady_state_units_yr": 190000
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
