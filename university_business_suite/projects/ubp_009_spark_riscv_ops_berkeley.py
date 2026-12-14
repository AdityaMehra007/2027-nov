"""Commercial B2B Project UBP-009: UC Berkeley RISC-V Silicon Verifier & Lakehouse Spark Ops."""

from __future__ import annotations

import json

META = {
    "project_id": "UBP-009",
    "rank": 9,
    "institution_id": "UNI-009",
    "university_name": "University of California, Berkeley",
    "country": "United States",
    "slug": "ubp_009_spark_riscv_ops_berkeley",
    "commercial_product_name": "UC Berkeley RISC-V Silicon Verifier & Lakehouse Spark Ops",
    "flagship_discipline": "Open Operating Systems & RISC-V",
    "signature_paper_title": "A Case for Redundant Arrays of Inexpensive Disks (RAID)",
    "target_b2b_buyers": "Data Platforms, Hardware Verification Teams",
    "primary_stack": "Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
    "monthly_b2b_price_usd": 4000.0,
    "estimated_delivery_cost_inr": 35000.0,
    "gross_margin_pct": 89.6,
    "linked_cosmos_ids": [
        11,
        61,
        111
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
