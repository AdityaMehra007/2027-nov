"""Commercial B2B Project UBP-013: Columbia Value-Investing Fundamentals & Climate Bond Pricer."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-013",
    "rank": 13,
    "institution_id": "UNI-013",
    "university_name": "Columbia University",
    "country": "United States",
    "slug": "ubp_013_intrinsic_value_bond_columbia",
    "commercial_product_name": "Columbia Value-Investing Fundamentals & Climate Bond Pricer",
    "flagship_discipline": "Value Investing & Financial Engineering",
    "signature_paper_title": "Security Analysis (Foundational Intrinsic Value Framework)",
    "target_b2b_buyers": "Credit Funds, ESG Fixed Income Desks",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 3900.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 92.38,
    "linked_cosmos_ids": [
        154,
        159,
        288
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
