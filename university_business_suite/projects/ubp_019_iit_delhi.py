"""Commercial B2B Project UBP-019: IIT Delhi AI Policy, Robotics & Clean Air Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-019",
    "rank": 19,
    "institution_id": "UNI-019",
    "university_name": "IIT Delhi",
    "country": "India",
    "slug": "ubp_019_iit_delhi",
    "commercial_product_name": "IIT Delhi AI Policy, Robotics & Clean Air Enterprise API",
    "flagship_discipline": "AI Policy, Robotics & Clean Air",
    "signature_paper_title": "Quantum Key Distribution over Deployed Metropolitan Fiber",
    "target_b2b_buyers": "Enterprise AI Policy, Robotics & Clean Air & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 2500.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 88.11,
    "linked_cosmos_ids": [
        65,
        192,
        248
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
