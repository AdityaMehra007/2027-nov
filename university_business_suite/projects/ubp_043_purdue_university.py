"""Commercial B2B Project UBP-043: Purdue University Aerospace Propulsion & Agri-Science Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-043",
    "rank": 43,
    "institution_id": "UNI-043",
    "university_name": "Purdue University",
    "country": "United States",
    "slug": "ubp_043_purdue_university",
    "commercial_product_name": "Purdue University Aerospace Propulsion & Agri-Science Enterprise API",
    "flagship_discipline": "Aerospace Propulsion & Agri-Science",
    "signature_paper_title": "3D Heterogeneous Chiplet Thermal Dissipation",
    "target_b2b_buyers": "Enterprise Aerospace Propulsion & Agri-Science & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 2500.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 88.11,
    "linked_cosmos_ids": [
        128,
        2,
        174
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
