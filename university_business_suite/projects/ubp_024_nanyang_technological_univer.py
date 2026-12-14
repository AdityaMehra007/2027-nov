"""Commercial B2B Project UBP-024: Nanyang Technological University Materials, Edge Robotics & Clean Grid Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-024",
    "rank": 24,
    "institution_id": "UNI-024",
    "university_name": "Nanyang Technological University (NTU)",
    "country": "Singapore",
    "slug": "ubp_024_nanyang_technological_univer",
    "commercial_product_name": "Nanyang Technological University Materials, Edge Robotics & Clean Grid Enterprise API",
    "flagship_discipline": "Materials, Edge Robotics & Clean Grid",
    "signature_paper_title": "Perovskite-Silicon Tandem Solar Efficiency Thresholds",
    "target_b2b_buyers": "Enterprise Materials, Edge Robotics & Clean Grid & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 2500.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 88.11,
    "linked_cosmos_ids": [
        182,
        238,
        276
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
