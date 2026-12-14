"""Global Market Unit Economics MK-20: Post-Quantum Cryptography & Error-Corrected QC API."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-20",
    "slug": "quantum_pqc_infrastructure",
    "market_name": "Post-Quantum Cryptography & Error-Corrected QC API",
    "buyer_persona": "Sovereign Clouds, Banking Core Security",
    "unit_label": "PQC Cluster/mo",
    "cost_price_usd": 820.0,
    "selling_price_usd": 5400.0,
    "contribution_margin_pct": 84.81,
    "cac_usd": 8800.0,
    "ltv_usd": 108000.0,
    "ltv_to_cac_ratio": 12.27,
    "payback_months": 1.9,
    "theoretical_steady_state_units_yr": 55000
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
