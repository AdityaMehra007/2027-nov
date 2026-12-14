"""Global Market Unit Economics MK-17: Zero-Loss Edge Routing, CDN & PBFT Telecom Mesh."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-17",
    "slug": "telecom_edge_quic_fabric",
    "market_name": "Zero-Loss Edge Routing, CDN & PBFT Telecom Mesh",
    "buyer_persona": "Carriers, Edge Cloud Operators",
    "unit_label": "Edge POP/mo",
    "cost_price_usd": 510.0,
    "selling_price_usd": 3600.0,
    "contribution_margin_pct": 85.83,
    "cac_usd": 5300.0,
    "ltv_usd": 64800.0,
    "ltv_to_cac_ratio": 12.23,
    "payback_months": 1.7,
    "theoretical_steady_state_units_yr": 95000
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
