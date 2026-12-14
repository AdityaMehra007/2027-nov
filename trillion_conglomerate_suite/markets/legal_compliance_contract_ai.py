"""Global Market Unit Economics MK-13: Global MSA, GDPR/DPDP & S-1/DRHP Compliance OS."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-13",
    "slug": "legal_compliance_contract_ai",
    "market_name": "Global MSA, GDPR/DPDP & S-1/DRHP Compliance OS",
    "buyer_persona": "General Counsel, Corporate Secretaries",
    "unit_label": "Entity Suite/mo",
    "cost_price_usd": 290.0,
    "selling_price_usd": 2800.0,
    "contribution_margin_pct": 89.64,
    "cac_usd": 3500.0,
    "ltv_usd": 50400.0,
    "ltv_to_cac_ratio": 14.4,
    "payback_months": 1.4,
    "theoretical_steady_state_units_yr": 150000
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
