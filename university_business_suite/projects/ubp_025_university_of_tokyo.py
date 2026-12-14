"""Commercial B2B Project UBP-025: University of Tokyo Quantum Optics, Robotics & Quakes Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-025",
    "rank": 25,
    "institution_id": "UNI-025",
    "university_name": "University of Tokyo (UTokyo)",
    "country": "Japan",
    "slug": "ubp_025_university_of_tokyo",
    "commercial_product_name": "University of Tokyo Quantum Optics, Robotics & Quakes Enterprise API",
    "flagship_discipline": "Quantum Optics, Robotics & Quakes",
    "signature_paper_title": "Optical Lattice Clocks at Fractional Uncertainty Below 10^-18",
    "target_b2b_buyers": "Enterprise Quantum Optics, Robotics & Quakes & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 2500.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 88.11,
    "linked_cosmos_ids": [
        175,
        198,
        245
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
