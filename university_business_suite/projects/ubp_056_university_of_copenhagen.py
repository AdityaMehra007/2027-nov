"""Commercial B2B Project UBP-056: University of Copenhagen Quantum Mechanics & Metabolic Biotech Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-056",
    "rank": 56,
    "institution_id": "UNI-056",
    "university_name": "University of Copenhagen",
    "country": "Denmark",
    "slug": "ubp_056_university_of_copenhagen",
    "commercial_product_name": "University of Copenhagen Quantum Mechanics & Metabolic Biotech Enterprise API",
    "flagship_discipline": "Quantum Mechanics & Metabolic Biotech",
    "signature_paper_title": "Scalable Solid-State Majorana Parity Readout",
    "target_b2b_buyers": "Enterprise Quantum Mechanics & Metabolic Biotech & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 1800.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 83.49,
    "linked_cosmos_ids": [
        167,
        93,
        17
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
