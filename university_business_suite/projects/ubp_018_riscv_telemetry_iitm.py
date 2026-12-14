"""Commercial B2B Project UBP-018: IIT Madras RISC-V SoC Telemetry & Edge Data Analytics Pod."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-018",
    "rank": 18,
    "institution_id": "UNI-018",
    "university_name": "IIT Madras",
    "country": "India",
    "slug": "ubp_018_riscv_telemetry_iitm",
    "commercial_product_name": "IIT Madras RISC-V SoC Telemetry & Edge Data Analytics Pod",
    "flagship_discipline": "Shakti RISC-V, Data Science & Hydro",
    "signature_paper_title": "Shakti Open-Source Pipelined RISC-V Core Verification",
    "target_b2b_buyers": "Automotive, Embedded IoT, GCCs",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 2900.0,
    "estimated_delivery_cost_inr": 25000.0,
    "gross_margin_pct": 89.75,
    "linked_cosmos_ids": [
        12,
        235,
        291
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
