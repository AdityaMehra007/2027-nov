"""Commercial B2B Project UBP-090: Trinity College Dublin Quaternions, Polymer Nanotech & MedTech Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-090",
    "rank": 90,
    "institution_id": "UNI-090",
    "university_name": "Trinity College Dublin",
    "country": "Ireland",
    "slug": "ubp_090_trinity_college_dublin",
    "commercial_product_name": "Trinity College Dublin Quaternions, Polymer Nanotech & MedTech Enterprise API",
    "flagship_discipline": "Quaternions, Polymer Nanotech & MedTech",
    "signature_paper_title": "On Quaternions; or on a New System of Imaginaries",
    "target_b2b_buyers": "Enterprise Quaternions, Polymer Nanotech & MedTech & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 1800.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 83.49,
    "linked_cosmos_ids": [
        269,
        31,
        91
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
