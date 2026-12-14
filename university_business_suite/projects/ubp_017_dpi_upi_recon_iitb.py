"""Commercial B2B Project UBP-017: IIT Bombay Population-Scale DPI UPI Reconciliation Engine."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-017",
    "rank": 17,
    "institution_id": "UNI-017",
    "university_name": "IIT Bombay",
    "country": "India",
    "slug": "ubp_017_dpi_upi_recon_iitb",
    "commercial_product_name": "IIT Bombay Population-Scale DPI UPI Reconciliation Engine",
    "flagship_discipline": "Systems, VLSI & Financial Engineering",
    "signature_paper_title": "Real-Time Settlement Graph Optimization for Population-Scale DPI",
    "target_b2b_buyers": "Payment Gateways, Banks, Indian FinTech",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 3000.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 90.09,
    "linked_cosmos_ids": [
        71,
        153,
        215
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
