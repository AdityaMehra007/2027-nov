"""Commercial B2B Project UBP-071: Shanghai Jiao Tong University Marine Engineering & Quantum Chips Enterprise API."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-071",
    "rank": 71,
    "institution_id": "UNI-071",
    "university_name": "Shanghai Jiao Tong University",
    "country": "China",
    "slug": "ubp_071_shanghai_jiao_tong_universit",
    "commercial_product_name": "Shanghai Jiao Tong University Marine Engineering & Quantum Chips Enterprise API",
    "flagship_discipline": "Marine Engineering & Quantum Chips",
    "signature_paper_title": "Programmable Large-Scale Photonic Boson Samplers",
    "target_b2b_buyers": "Enterprise Marine Engineering & Quantum Chips & GCC Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 1800.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 83.49,
    "linked_cosmos_ids": [
        212,
        198,
        182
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
