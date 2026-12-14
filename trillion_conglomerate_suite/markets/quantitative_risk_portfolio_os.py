"""Global Market Unit Economics MK-11: Black-Litterman & BSM Institutional Risk Engine."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-11",
    "slug": "quantitative_risk_portfolio_os",
    "market_name": "Black-Litterman & BSM Institutional Risk Engine",
    "buyer_persona": "Asset Managers, Quant Funds, Family Offices",
    "unit_label": "Desk License/mo",
    "cost_price_usd": 750.0,
    "selling_price_usd": 6000.0,
    "contribution_margin_pct": 87.5,
    "cac_usd": 9500.0,
    "ltv_usd": 120000.0,
    "ltv_to_cac_ratio": 12.63,
    "payback_months": 1.8,
    "theoretical_steady_state_units_yr": 70000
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
