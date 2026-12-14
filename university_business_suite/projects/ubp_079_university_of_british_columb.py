"""Commercial B2B Project UBP-079: University of British Columbia mRNA Lipid Nanoparticles & Quantum Materials Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-079",
    "rank": 79,
    "institution_id": "UNI-079",
    "university_name": "University of British Columbia (UBC)",
    "country": "Canada",
    "slug": "ubp_079_university_of_british_columb",
    "commercial_product_name": "University of British Columbia mRNA Lipid Nanoparticles & Quantum Materials Enterprise API",
    "flagship_discipline": "mRNA Lipid Nanoparticles & Quantum Materials",
    "signature_paper_title": "Ionizable Lipid Nanoparticles for Nucleic Acid Delivery",
    "target_b2b_buyers": "Enterprise mRNA Lipid Nanoparticles & Quantum Materials & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 1800.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 83.49,
    "linked_cosmos_ids": [
        236,
        254,
        270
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
