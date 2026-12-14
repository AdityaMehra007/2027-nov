"""Commercial B2B Project UBP-006: Caltech Neural-Operator PDE & Aerospace Telemetry Cloud."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-006",
    "rank": 6,
    "institution_id": "UNI-006",
    "university_name": "California Institute of Technology (Caltech)",
    "country": "United States",
    "slug": "ubp_006_neural_operator_pde_caltech",
    "commercial_product_name": "Caltech Neural-Operator PDE & Aerospace Telemetry Cloud",
    "flagship_discipline": "Aerospace, Jet Propulsion & Physics",
    "signature_paper_title": "Fourier Neural Operator for Parametric Partial Differential Equations",
    "target_b2b_buyers": "Energy Engineering, Defense & Mobility Twins",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 4200.0,
    "estimated_delivery_cost_inr": 35000.0,
    "gross_margin_pct": 90.09,
    "linked_cosmos_ids": [
        161,
        171,
        271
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
