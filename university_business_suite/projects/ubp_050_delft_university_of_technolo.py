"""Commercial B2B Project UBP-050: Delft University of Technology Flood Resilience, QuTech & Photonic Chips Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-050",
    "rank": 50,
    "institution_id": "UNI-050",
    "university_name": "Delft University of Technology (TU Delft)",
    "country": "Netherlands",
    "slug": "ubp_050_delft_university_of_technolo",
    "commercial_product_name": "Delft University of Technology Flood Resilience, QuTech & Photonic Chips Enterprise API",
    "flagship_discipline": "Flood Resilience, QuTech & Photonic Chips",
    "signature_paper_title": "Multinode Quantum Network of Remote Solid-State Qubits",
    "target_b2b_buyers": "Enterprise Flood Resilience, QuTech & Photonic Chips & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 2500.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 88.11,
    "linked_cosmos_ids": [
        149,
        51,
        251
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
