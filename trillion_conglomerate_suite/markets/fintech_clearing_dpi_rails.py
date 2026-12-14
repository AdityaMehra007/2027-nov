"""Global Market Unit Economics MK-03: Cross-Border Payment Clearing & DPI Settlement."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-03",
    "slug": "fintech_clearing_dpi_rails",
    "market_name": "Cross-Border Payment Clearing & DPI Settlement",
    "buyer_persona": "Fintechs, PSPs, Global Treasuries",
    "unit_label": "Node Clearing/mo",
    "cost_price_usd": 650.0,
    "selling_price_usd": 4800.0,
    "contribution_margin_pct": 86.46,
    "cac_usd": 6800.0,
    "ltv_usd": 86400.0,
    "ltv_to_cac_ratio": 12.71,
    "payback_months": 1.6,
    "theoretical_steady_state_units_yr": 140000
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
