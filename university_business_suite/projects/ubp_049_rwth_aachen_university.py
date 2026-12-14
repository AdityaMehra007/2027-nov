"""Commercial B2B Project UBP-049: RWTH Aachen University Metallurgy, EV Drives & Factory Automation Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-049",
    "rank": 49,
    "institution_id": "UNI-049",
    "university_name": "RWTH Aachen University",
    "country": "Germany",
    "slug": "ubp_049_rwth_aachen_university",
    "commercial_product_name": "RWTH Aachen University Metallurgy, EV Drives & Factory Automation Enterprise API",
    "flagship_discipline": "Metallurgy, EV Drives & Factory Automation",
    "signature_paper_title": "Hydrogen Direct-Reduction Steelmaking Kinetics",
    "target_b2b_buyers": "Enterprise Metallurgy, EV Drives & Factory Automation & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 2500.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 88.11,
    "linked_cosmos_ids": [
        146,
        44,
        240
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
