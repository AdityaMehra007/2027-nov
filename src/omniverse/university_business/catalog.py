"""Commercial B2B Business Project Catalog derived from ALL 100 Top Global Universities."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from typing import Any

from omniverse.omniversal import ACADEMY_100_UNIVERSITIES


@dataclass(frozen=True)
class UniversityBusinessProject:
    """Actionable B2B productized project derived from a top university's research lineage."""

    project_id: str
    rank: int
    institution_id: str
    university_name: str
    country: str
    slug: str
    commercial_product_name: str
    flagship_discipline: str
    signature_paper_title: str
    target_b2b_buyers: str
    primary_stack: str
    monthly_b2b_price_usd: float
    estimated_delivery_cost_inr: float
    gross_margin_pct: float
    linked_cosmos_ids: tuple[int, ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


_FLAGSHIP_PRODUCTS: dict[str, tuple[str, str, str, float]] = {
    "UNI-001": ("MIT Post-Quantum Signature & Fusion Grid Dispatch SaaS", "crypto_grid_mit", "Utilities, Energy Traders, Fintech Infosec", 4_500.0),
    "UNI-002": ("Stanford Tiled FlashAttention & MoE Inference Cost Router", "flash_attention_router_stanford", "AI Startups, Cloud Inference Teams, Enterprise ML", 5_000.0),
    "UNI-003": ("Harvard Black-Litterman Treasury & Constitutional AI Governance", "black_litterman_gov_harvard", "Asset Managers, CFO Treasury, AI Risk Officers", 4_800.0),
    "UNI-004": ("Oxford Formal Safety Verifier & Sovereign Contract Auditor", "formal_safety_auditor_oxford", "LegalTech, DeFi Security, GovTech Regulators", 4_200.0),
    "UNI-005": ("Cambridge Formal Proof & Photonic Workload Scheduler", "formal_proof_scheduler_cambridge", "Chip Makers, Financial Clearinghouses", 4_000.0),
    "UNI-006": ("Caltech Neural-Operator PDE & Aerospace Telemetry Cloud", "neural_operator_pde_caltech", "Energy Engineering, Defense & Mobility Twins", 4_200.0),
    "UNI-007": ("ETH Zurich BFT Consensus & Precision Robotics Twin", "bft_robotics_twin_eth", "Industrial Robotics, L1/L2 Settlement Networks", 4_400.0),
    "UNI-008": ("Princeton Nash Clearing Mechanism & Zero-Knowledge Auditor", "nash_zk_clearing_princeton", "B2B Marketplaces, Private Exchanges", 4_200.0),
    "UNI-009": ("UC Berkeley RISC-V Silicon Verifier & Lakehouse Spark Ops", "spark_riscv_ops_berkeley", "Data Platforms, Hardware Verification Teams", 4_000.0),
    "UNI-010": ("CMU Self-Healing LLVM Compiler & Autonomous Swarm Control", "compiler_swarm_cmu", "DevTools Vendors, Warehouse Robotics", 4_300.0),
    "UNI-011": ("UChicago Microstructure Limit-Order & Liquidity Monitor", "orderbook_liquidity_uchicago", "Prop Desks, Fintech Treasury, Brokerages", 4_500.0),
    "UNI-012": ("Wharton BSM Options Hedger & ROIC-WACC Capital Allocator", "bsm_roic_allocator_wharton", "Private Equity, Corporate FP&A, Holding Cos", 4_200.0),
    "UNI-013": ("Columbia Value-Investing Fundamentals & Climate Bond Pricer", "intrinsic_value_bond_columbia", "Credit Funds, ESG Fixed Income Desks", 3_900.0),
    "UNI-016": ("IISc Bengaluru Sovereign Grid & Monsoon Geospatial Flood API", "geospatial_grid_iisc", "Indian Logistics, InsurTech, Smart Cities", 2_800.0),
    "UNI-017": ("IIT Bombay Population-Scale DPI UPI Reconciliation Engine", "dpi_upi_recon_iitb", "Payment Gateways, Banks, Indian FinTech", 3_000.0),
    "UNI-018": ("IIT Madras RISC-V SoC Telemetry & Edge Data Analytics Pod", "riscv_telemetry_iitm", "Automotive, Embedded IoT, GCCs", 2_900.0),
}


def _clean_slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


def list_university_business_projects() -> tuple[UniversityBusinessProject, ...]:
    """Generate clean commercial B2B products mapped 1-to-1 with all 100 top global universities."""
    out: list[UniversityBusinessProject] = []
    for uni in ACADEMY_100_UNIVERSITIES:
        bespoke = _FLAGSHIP_PRODUCTS.get(uni.institution_id)
        if bespoke is not None:
            product_name, slug_suffix, buyers, monthly_usd = bespoke
        else:
            short_uni = _clean_slug(uni.name.split("(")[0])[:28].strip("_")
            product_name = f"{uni.name.split('(')[0].strip()} {uni.flagship_discipline} Enterprise API"
            slug_suffix = short_uni
            buyers = f"Enterprise {uni.flagship_discipline} & GCC Teams"
            monthly_usd = 2_500.0 if uni.rank <= 50 else 1_800.0

        cost_inr = 35_000.0 if monthly_usd >= 4_000.0 else 25_000.0
        rev_inr = monthly_usd * 84.10
        margin_pct = round(((rev_inr - cost_inr) / max(rev_inr, 1.0)) * 100.0, 2)

        out.append(
            UniversityBusinessProject(
                project_id=f"UBP-{uni.rank:03d}",
                rank=uni.rank,
                institution_id=uni.institution_id,
                university_name=uni.name,
                country=uni.country,
                slug=f"ubp_{uni.rank:03d}_{slug_suffix}",
                commercial_product_name=product_name,
                flagship_discipline=uni.flagship_discipline,
                signature_paper_title=uni.signature_paper_title,
                target_b2b_buyers=buyers,
                primary_stack="Python / FastAPI / SQLite / NumPy / Rust / TypeScript",
                monthly_b2b_price_usd=monthly_usd,
                estimated_delivery_cost_inr=cost_inr,
                gross_margin_pct=margin_pct,
                linked_cosmos_ids=uni.linked_cosmos_ids,
            )
        )
    return tuple(out)
