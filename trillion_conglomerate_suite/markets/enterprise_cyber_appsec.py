"""Global Market Unit Economics MK-02: Zero-Trust AppSec, AST & Merkle SBOM Shield."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-02",
    "slug": "enterprise_cyber_appsec",
    "market_name": "Zero-Trust AppSec, AST & Merkle SBOM Shield",
    "buyer_persona": "CISOs, Regulated Banks, SaaS Security",
    "unit_label": "Org License/mo",
    "cost_price_usd": 380.0,
    "selling_price_usd": 3800.0,
    "contribution_margin_pct": 90.0,
    "cac_usd": 5100.0,
    "ltv_usd": 68400.0,
    "ltv_to_cac_ratio": 13.41,
    "payback_months": 1.5,
    "theoretical_steady_state_units_yr": 180000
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
