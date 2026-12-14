"""Commercial B2B Project UBP-012: Wharton BSM Options Hedger & ROIC-WACC Capital Allocator."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-012",
    "rank": 12,
    "institution_id": "UNI-012",
    "university_name": "University of Pennsylvania (Wharton)",
    "country": "United States",
    "slug": "ubp_012_bsm_roic_allocator_wharton",
    "commercial_product_name": "Wharton BSM Options Hedger & ROIC-WACC Capital Allocator",
    "flagship_discipline": "Corporate Finance, Valuation & AI Strategy",
    "signature_paper_title": "The Cost of Capital, Corporation Finance and the Theory of Investment",
    "target_b2b_buyers": "Private Equity, Corporate FP&A, Holding Cos",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 4200.0,
    "estimated_delivery_cost_inr": 35000.0,
    "gross_margin_pct": 90.09,
    "linked_cosmos_ids": [
        156,
        202,
        285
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
