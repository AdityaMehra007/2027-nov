"""Commercial B2B Project UBP-008: Princeton Nash Clearing Mechanism & Zero-Knowledge Auditor."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-008",
    "rank": 8,
    "institution_id": "UNI-008",
    "university_name": "Princeton University",
    "country": "United States",
    "slug": "ubp_008_nash_zk_clearing_princeton",
    "commercial_product_name": "Princeton Nash Clearing Mechanism & Zero-Knowledge Auditor",
    "flagship_discipline": "Theoretical CS, Quant Finance & Plasma",
    "signature_paper_title": "Non-Cooperative Games",
    "target_b2b_buyers": "B2B Marketplaces, Private Exchanges",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 4200.0,
    "estimated_delivery_cost_inr": 35000.0,
    "gross_margin_pct": 90.09,
    "linked_cosmos_ids": [
        31,
        155,
        265
    ]
}


def run_business_simulation(active_clients: int = 2) -> dict[str, object]:
    """Simulate B2B recurring quotes keeping settled cash separate until payment settles."""
    projected_mrr_usd = round(active_clients * float(META['monthly_b2b_price_usd']), 2)
    return {
        "project_id": META["project_id"],
        "university": META["university_name"],
        "product": META["commercial_product_name"],
        "projected_pipeline_mrr_usd": projected_mrr_usd,
        "reconciled_collected_revenue_inr": 0.0,
        "settled_vs_pipeline_isolated": True,
    }


if __name__ == "__main__":
    print(json.dumps(run_business_simulation(), indent=2))
