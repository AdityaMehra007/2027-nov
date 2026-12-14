"""Commercial B2B Project UBP-028: University of Toronto Deep Learning & Vector Search Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-028",
    "rank": 28,
    "institution_id": "UNI-028",
    "university_name": "University of Toronto",
    "country": "Canada",
    "slug": "ubp_028_university_of_toronto",
    "commercial_product_name": "University of Toronto Deep Learning & Vector Search Enterprise API",
    "flagship_discipline": "Deep Learning & Vector Search",
    "signature_paper_title": "ImageNet Classification with Deep Convolutional Neural Networks",
    "target_b2b_buyers": "Enterprise Deep Learning & Vector Search & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 2500.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 88.11,
    "linked_cosmos_ids": [
        102,
        108,
        224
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
