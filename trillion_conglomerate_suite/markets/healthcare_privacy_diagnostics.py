"""Global Market Unit Economics MK-09: Privacy-Preserving Hospital & Clinical AI Ops."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-09",
    "slug": "healthcare_privacy_diagnostics",
    "market_name": "Privacy-Preserving Hospital & Clinical AI Ops",
    "buyer_persona": "Hospital Networks, HealthTech",
    "unit_label": "Clinic Hub/mo",
    "cost_price_usd": 580.0,
    "selling_price_usd": 4200.0,
    "contribution_margin_pct": 86.19,
    "cac_usd": 6500.0,
    "ltv_usd": 79800.0,
    "ltv_to_cac_ratio": 12.28,
    "payback_months": 1.8,
    "theoretical_steady_state_units_yr": 125000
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
