"""Commercial B2B Project UBP-005: Cambridge Formal Proof & Photonic Workload Scheduler."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-005",
    "rank": 5,
    "institution_id": "UNI-005",
    "university_name": "University of Cambridge",
    "country": "United Kingdom",
    "slug": "ubp_005_formal_proof_scheduler_cambridge",
    "commercial_product_name": "Cambridge Formal Proof & Photonic Workload Scheduler",
    "flagship_discipline": "Formal Computing & Fundamental Physics",
    "signature_paper_title": "On Computable Numbers with an Application to the Entscheidungsproblem",
    "target_b2b_buyers": "Chip Makers, Financial Clearinghouses",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 4000.0,
    "estimated_delivery_cost_inr": 35000.0,
    "gross_margin_pct": 89.6,
    "linked_cosmos_ids": [
        5,
        21,
        260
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
