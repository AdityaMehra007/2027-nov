"""Commercial B2B Project UBP-016: IISc Bengaluru Sovereign Grid & Monsoon Geospatial Flood API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-016",
    "rank": 16,
    "institution_id": "UNI-016",
    "university_name": "Indian Institute of Science (IISc Bengaluru)",
    "country": "India",
    "slug": "ubp_016_geospatial_grid_iisc",
    "commercial_product_name": "IISc Bengaluru Sovereign Grid & Monsoon Geospatial Flood API",
    "flagship_discipline": "Aerospace, Edge AI & Sovereign Grids",
    "signature_paper_title": "High-Efficiency Edge Telemetry & Geospatial Resilience Kernels",
    "target_b2b_buyers": "Indian Logistics, InsurTech, Smart Cities",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 2800.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 89.38,
    "linked_cosmos_ids": [
        172,
        205,
        295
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
