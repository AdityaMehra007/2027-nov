"""Global Market Unit Economics MK-15: Protein, Chemistry & Clinical Trial Compute Cloud."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-15",
    "slug": "biotech_molecular_compute",
    "market_name": "Protein, Chemistry & Clinical Trial Compute Cloud",
    "buyer_persona": "Biopharma R&D, CROs",
    "unit_label": "Compute Lab/mo",
    "cost_price_usd": 900.0,
    "selling_price_usd": 5200.0,
    "contribution_margin_pct": 82.69,
    "cac_usd": 8400.0,
    "ltv_usd": 104000.0,
    "ltv_to_cac_ratio": 12.38,
    "payback_months": 1.9,
    "theoretical_steady_state_units_yr": 60000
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
