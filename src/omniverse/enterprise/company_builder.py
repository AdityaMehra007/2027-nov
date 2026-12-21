"""Full Company Operating System Builder integrating entity, cap table, org, tech, compliance, and ledger."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any

from omniverse.global_money.industries_empire import GlobalIndustriesEngine
from omniverse.global_money.world_gdp_moneyflow import (
    AccountingEntry,
    DoubleEntryLedger,
)


@dataclass(frozen=True)
class CompanyBlueprintRequest:
    """Parameters for building a complete company operating blueprint."""

    company_name: str
    jurisdiction: str
    industry_id: str
    initial_authorized_shares: int
    seed_capital_usd: Decimal


_CORE_DEPARTMENTS: tuple[dict[str, str], ...] = (
    {"id": "DEPT-01", "name": "Executive & Capital Allocation", "mandate": "Strategy, governance, HITL approvals, board reporting"},
    {"id": "DEPT-02", "name": "Platform & Core Engineering", "mandate": "Backend APIs, distributed systems, databases, reliability"},
    {"id": "DEPT-03", "name": "Frontend, Design Systems & UX", "mandate": "Web/mobile UI, WCAG accessibility, Figma-to-code fidelity"},
    {"id": "DEPT-04", "name": "AI, Agents, RAG & Evals", "mandate": "LLM routing, Hybrid RAG, golden evals, red-teaming"},
    {"id": "DEPT-05", "name": "Security, AppSec & Compliance", "mandate": "Threat modeling, SOC 2 / ISO 27001 / DPDP, SBOMs"},
    {"id": "DEPT-06", "name": "Finance, Treasury & Accounting", "mandate": "Double-entry ledger, 3-statement FP&A, GST-LUT / FEMA"},
    {"id": "DEPT-07", "name": "Product Management & Research", "mandate": "Customer discovery, PRDs, pricing, competitive intel"},
    {"id": "DEPT-08", "name": "Growth, SEO & Revenue Ops", "mandate": "Programmatic SEO, lifecycle emails, CRM, unit economics"},
    {"id": "DEPT-09", "name": "Customer Success & Support", "mandate": "Onboarding, SLAs, ticket triage, NRR retention"},
    {"id": "DEPT-10", "name": "People, Talent & GCC Operations", "mandate": "124+ JD hiring rubrics, compensation bands, onboarding"},
)

_COMPLIANCE_INSTRUMENTS: tuple[str, ...] = (
    "Certificate of Incorporation & Bylaws / MOA+AOA",
    "Founder Stock Purchase + 83(b) Election",
    "ESOP / RSU Equity Incentive Plan",
    "0%-GST Letter of Undertaking (LUT) & FEMA e-FIRC",
    "SOC 2 Type II & ISO 27001 Security Controls",
    "GDPR & India DPDP Act Data Processing Addendum (DPA)",
    "Transfer Pricing & Intercompany Services Agreement",
)


class FullCompanyBuilder:
    """Composes industry blueprints and double-entry ledgers into a full company operating OS."""

    def __init__(self) -> None:
        self._industries = GlobalIndustriesEngine()

    def build_company(self, req: CompanyBlueprintRequest) -> dict[str, Any]:
        """Generate a complete company architecture, cap table, org chart, and opening ledger."""
        if req.initial_authorized_shares <= 0:
            raise ValueError("initial_authorized_shares must be positive")
        if req.seed_capital_usd < Decimal("0.00"):
            raise ValueError("seed_capital_usd cannot be negative")

        industry_bp = self._industries.generate_build_blueprint(req.industry_id)

        founders_shares = int(req.initial_authorized_shares * 0.70)
        esop_shares = int(req.initial_authorized_shares * 0.15)
        investor_shares = req.initial_authorized_shares - founders_shares - esop_shares

        ledger = DoubleEntryLedger()
        if req.seed_capital_usd > Decimal("0.00"):
            ledger.post_balanced_transaction(
                txn_id="EQ-OPEN-001",
                description="Opening paid-in capital commitment (pipeline/equity reserve)",
                debits=[AccountingEntry("Capital Commitment Receivable", "ASSET", req.seed_capital_usd)],
                credits=[AccountingEntry("Paid-In Capital Reserve", "EQUITY", req.seed_capital_usd)],
                is_settled_cash=False,
            )

        return {
            "company_name": req.company_name,
            "jurisdiction": req.jurisdiction,
            "industry": industry_bp,
            "cap_table": {
                "total_shares": req.initial_authorized_shares,
                "founders_shares": founders_shares,
                "founders_pct": Decimal("70.00"),
                "esop_shares": esop_shares,
                "esop_pool_pct": Decimal("15.00"),
                "investor_reserve_shares": investor_shares,
                "investor_reserve_pct": Decimal("15.00"),
            },
            "departments": list(_CORE_DEPARTMENTS),
            "compliance_instruments": list(_COMPLIANCE_INSTRUMENTS),
            "ledger": ledger.trial_balance(),
            "gate_status": "GATED_PENDING_APPROVAL",
        }
