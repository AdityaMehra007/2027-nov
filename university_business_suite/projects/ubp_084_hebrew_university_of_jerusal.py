"""Commercial B2B Project UBP-084: Hebrew University of Jerusalem Game Theory & Autonomous Driving ADAS Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-084",
    "rank": 84,
    "institution_id": "UNI-084",
    "university_name": "Hebrew University of Jerusalem",
    "country": "Israel",
    "slug": "ubp_084_hebrew_university_of_jerusal",
    "commercial_product_name": "Hebrew University of Jerusalem Game Theory & Autonomous Driving ADAS Enterprise API",
    "flagship_discipline": "Game Theory & Autonomous Driving ADAS",
    "signature_paper_title": "On a Formal Model of Safe and Scalable Self-Driving Cars",
    "target_b2b_buyers": "Enterprise Game Theory & Autonomous Driving ADAS & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 1800.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 83.49,
    "linked_cosmos_ids": [
        251,
        289,
        25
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
