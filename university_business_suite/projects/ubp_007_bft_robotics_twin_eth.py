"""Commercial B2B Project UBP-007: ETH Zurich BFT Consensus & Precision Robotics Twin."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-007",
    "rank": 7,
    "institution_id": "UNI-007",
    "university_name": "ETH Zurich",
    "country": "Switzerland",
    "slug": "ubp_007_bft_robotics_twin_eth",
    "commercial_product_name": "ETH Zurich BFT Consensus & Precision Robotics Twin",
    "flagship_discipline": "Precision Robotics, Crypto & Systems",
    "signature_paper_title": "Systematic Design of Decentralized Sovereign Consensus Protocols",
    "target_b2b_buyers": "Industrial Robotics, L1/L2 Settlement Networks",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 4400.0,
    "estimated_delivery_cost_inr": 35000.0,
    "gross_margin_pct": 90.54,
    "linked_cosmos_ids": [
        2,
        195,
        241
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
