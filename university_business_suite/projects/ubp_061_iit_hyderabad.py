"""Commercial B2B Project UBP-061: IIT Hyderabad 5G/6G Wireless & Fractal Edge AI Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-061",
    "rank": 61,
    "institution_id": "UNI-061",
    "university_name": "IIT Hyderabad",
    "country": "India",
    "slug": "ubp_061_iit_hyderabad",
    "commercial_product_name": "IIT Hyderabad 5G/6G Wireless & Fractal Edge AI Enterprise API",
    "flagship_discipline": "5G/6G Wireless & Fractal Edge AI",
    "signature_paper_title": "Low-Latency Autonomous Edge Inference Scheduling",
    "target_b2b_buyers": "Enterprise 5G/6G Wireless & Fractal Edge AI & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 1800.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 83.49,
    "linked_cosmos_ids": [
        182,
        128,
        72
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
