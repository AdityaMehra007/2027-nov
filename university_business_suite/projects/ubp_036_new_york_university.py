"""Commercial B2B Project UBP-036: New York University Applied Mathematics & Quant Markets Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-036",
    "rank": 36,
    "institution_id": "UNI-036",
    "university_name": "New York University (NYU)",
    "country": "United States",
    "slug": "ubp_036_new_york_university",
    "commercial_product_name": "New York University Applied Mathematics & Quant Markets Enterprise API",
    "flagship_discipline": "Applied Mathematics & Quant Markets",
    "signature_paper_title": "Gradient-Based Learning Applied to Document Recognition",
    "target_b2b_buyers": "Enterprise Applied Mathematics & Quant Markets & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 2500.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 88.11,
    "linked_cosmos_ids": [
        107,
        253,
        97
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
