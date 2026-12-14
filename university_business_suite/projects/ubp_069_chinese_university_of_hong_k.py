"""Commercial B2B Project UBP-069: Chinese University of Hong Kong Non-Invasive Genomics & Vision Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-069",
    "rank": 69,
    "institution_id": "UNI-069",
    "university_name": "Chinese University of Hong Kong (CUHK)",
    "country": "Hong Kong SAR",
    "slug": "ubp_069_chinese_university_of_hong_k",
    "commercial_product_name": "Chinese University of Hong Kong Non-Invasive Genomics & Vision Enterprise API",
    "flagship_discipline": "Non-Invasive Genomics & Vision",
    "signature_paper_title": "Maternal Plasma DNA Sequencing Diagnostics",
    "target_b2b_buyers": "Enterprise Non-Invasive Genomics & Vision & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 1800.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 83.49,
    "linked_cosmos_ids": [
        206,
        184,
        160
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
