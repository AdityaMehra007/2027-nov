"""Global Corporate Paperwork (Past/Present/Future), Landmark Research Papers & 20-Market Cost/Selling Catalog."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class PaperworkInstrument:
    """Institutional, legal, tax, regulatory, or governance instrument spanning Past, Present, or Future."""

    doc_id: str
    horizon: str
    jurisdiction: str
    document_name: str
    governing_authority: str
    mandatory_clauses_and_controls: str
    failure_mode_mitigated: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class ResearchPaperSpec:
    """Foundational or frontier research paper mapped directly into verifiable algorithms."""

    paper_id: str
    era: str
    year: int
    title: str
    authors_institution: str
    core_breakthrough: str
    commercial_system_mapping: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class GlobalMarketPricingSpec:
    """Unit-economics model for an enterprise B2B/SaaS/infrastructure market with explicit cost vs selling price."""

    market_id: str
    slug: str
    market_name: str
    buyer_persona: str
    unit_label: str
    cost_price_usd: float
    selling_price_usd: float
    contribution_margin_pct: float
    cac_usd: float
    ltv_usd: float
    ltv_to_cac_ratio: float
    payback_months: float
    theoretical_steady_state_units_yr: int

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


GLOBAL_PAPERWORK_CORPUS_18: tuple[PaperworkInstrument, ...] = (
    PaperworkInstrument("PW-01", "PAST", "Global Historical", "Double-Entry Accounting Ledger (Pacioli 1494)", "Chartered Accounting Boards", "sum(debits) == sum(credits), trial balance, immutable journal", "Phantom profit & unbacked cash claims"),
    PaperworkInstrument("PW-02", "PAST", "UK / Commonwealth / US", "Limited Liability Corporate Charter & Share Registry", "Companies House / Secretary of State", "Limited liability firewall, cap table par value, board resolutions", "Personal founder liability & equity disputes"),
    PaperworkInstrument("PW-03", "PAST", "Bretton Woods / Cross-Border", "Bill of Lading, Letter of Credit & Commercial Invoice", "ICC / Customs / Correspondent Banks", "Incoterms 2020, HS codes, documentary credit settlement proof", "Non-payment & stranded physical/digital shipments"),
    PaperworkInstrument("PW-04", "PAST", "US / Global IP", "PIIA / IP Assignment & Patent Cooperation Treaty (PCT)", "USPTO / WIPO / IPO India", "Work-for-hire invention assignment, clean chain of title", "VC/M&A deal failure on contested IP ownership"),
    PaperworkInstrument("PW-05", "PAST", "Basel / Solvency", "Double-Entry Capital Adequacy & Counterparty Clearing Spec", "BIS / Central Banks", "LCR liquidity coverage >= 100%, strict tier-1 reserve ratios", "Bank-run insolvency during liquidity squeeze"),
    PaperworkInstrument("PW-06", "PRESENT", "India (MCA / DPI)", "MCA SPICe+ Incorporation, MOA/AOA & PAN/TAN", "Ministry of Corporate Affairs (India)", "Director KYC, authorized capital, statutory auditor appointment", "Invalid domestic contracting & tax penalties"),
    PaperworkInstrument("PW-07", "PRESENT", "India (CBIC GST)", "GST Registration & 0%-IGST Export LUT (RFD-11)", "GST Council India", "Annual LUT renewal, SAC code 998314/998313 zero-rated IT export", "18% working-capital lockup on overseas SaaS sales"),
    PaperworkInstrument("PW-08", "PRESENT", "India (RBI / FEMA)", "FIRA / e-FIRC, EDPMS & RBI ODI/FDI FC-GPR Filings", "Reserve Bank of India & AD Banks", "Inward remittance reconciliation within 90 days, purpose codes", "Frozen export receipts & FEMA compounding penalties"),
    PaperworkInstrument("PW-09", "PRESENT", "USA (Delaware / IRS)", "Delaware C-Corp Certificate of Incorporation, 83(b) & Form 5472", "Delaware Division of Corporations / IRS", "83(b) election within 30 days, W-8BEN-E / W-9, 1099/corporate filings", "25k USD Form 5472 penalties & founder tax shock"),
    PaperworkInstrument("PW-10", "PRESENT", "Global Enterprise B2B", "Master Services Agreement (MSA), SOW, SLA & DPA", "Commercial Legal Counsel", "Liability cap, IP indemnification, net-30 terms, GDPR/DPDP DPA", "Unlimited liability & uncollectible milestone scope creep"),
    PaperworkInstrument("PW-11", "PRESENT", "Security & Trust", "SOC 2 Type II & ISO/IEC 27001 ISMS Controls", "AICPA / ISO Certification Bodies", "Least-privilege RBAC, immutable logs, incident response, vulnerability scan", "Blocked enterprise procurement above $50k ACV"),
    PaperworkInstrument("PW-12", "PRESENT", "India & EU Privacy", "India DPDP Act 2023 & EU GDPR Cross-Border SCCs", "Data Protection Board / EDPB", "Explicit consent receipts, data minimization, breach SLA notification", "Regulatory fines up to 4% global turnover or INR 250Cr"),
    PaperworkInstrument("PW-13", "PRESENT", "Cross-Border Group", "OECD Intercompany Transfer Pricing Study (Arm's Length)", "OECD / IRS Sec 482 / Income Tax India", "Cost-plus markup benchmarking, intercompany R&D agreement", "Double taxation audits between India Hub & US HoldCo"),
    PaperworkInstrument("PW-14", "PRESENT", "Audit & Financials", "Audited 3-Statement GAAP / Ind-AS Financials & Cash Ledger", "ICAI / PCAOB Auditors", "Strict separation of Reconciled Collected Revenue vs Pipeline quotes", "Valuation restatement or fraud disqualification"),
    PaperworkInstrument("PW-15", "FUTURE", "Venture & M&A", "Priced Equity Term Sheet, SAFE, 409A Valuation & Data Room", "Institutional Capital Markets", "1x non-participating liq pref, clean clean-room diligence index", "Punitive dilution & broken syndication rounds"),
    PaperworkInstrument("PW-16", "FUTURE", "AI Regulation", "EU AI Act Annex III Model Card & OWASP LLM Safety Dossier", "EU AI Office / NIST AI RMF", "100-case adversarial red-team receipts, corrigibility off-switch proof", "Mandatory market ban for high-risk unverified AI"),
    PaperworkInstrument("PW-17", "FUTURE", "Post-Quantum & Sovereign", "NIST FIPS 203/204 Post-Quantum Migration & SBOM Attestation", "NIST / CISA / CERT-In", "Signed Merkle SBOM manifests & quantum-safe key exchange readiness", "Harvest-now-decrypt-later state espionage risk"),
    PaperworkInstrument("PW-18", "FUTURE", "Public Markets (IPO)", "SEC Form S-1 / SEBI DRHP & SOX Section 404 Internal Controls", "SEC / SEBI / NYSE / NSE", "PCAOB 3-year audits, internal automated financial controls, ESG disclosure", "Failed IPO listing or post-listing trading halt"),
)

RESEARCH_PAPERS_16: tuple[ResearchPaperSpec, ...] = (
    ResearchPaperSpec("RP-01", "PAST", 1936, "On Computable Numbers, with an Application to the Entscheidungsproblem", "Alan Turing (Cambridge)", "Universal Turing Machine formalizing general-purpose computation", "Core VM, compilers & verified agent execution"),
    ResearchPaperSpec("RP-02", "PAST", 1948, "A Mathematical Theory of Communication", "Claude Shannon (MIT / Bell Labs)", "Entropy H(X), noisy-channel coding & information capacity", "Compression, telemetry buses & prompt density scoring"),
    ResearchPaperSpec("RP-03", "PAST", 1973, "The Pricing of Options and Corporate Liabilities", "Black, Scholes & Merton (Chicago / MIT)", "Continuous-time risk-neutral option pricing PDE", "Wharton/Chicago BSM hedging engine in V9B"),
    ResearchPaperSpec("RP-04", "PAST", 1978, "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems", "Rivest, Shamir & Adleman (MIT)", "Modular exponentiation trapdoor signatures", "MIT RSA kernel & cryptographic attestation in V9B/V11B"),
    ResearchPaperSpec("RP-05", "PAST", 1992, "Global Portfolio Optimization (Black-Litterman)", "Fischer Black & Robert Litterman", "Bayesian equilibrium prior combined with investor views", "Harvard Black-Litterman capital allocation engine"),
    ResearchPaperSpec("RP-06", "PAST", 1999, "Practical Byzantine Fault Tolerance (PBFT)", "Castro & Liskov (MIT CSAIL)", "State machine replication tolerating f < n/3 Byzantine nodes", "ETH Zurich & Planetary 3f+1 quorum engine"),
    ResearchPaperSpec("RP-07", "PAST", 2008, "Bitcoin: A Peer-to-Peer Electronic Cash System & Merkle Chains", "Satoshi Nakamoto / Ralph Merkle", "Append-only SHA-256 hash chain & tamper-evident consensus", "Merkle SBOM & BrandOps/Ledger hash chains"),
    ResearchPaperSpec("RP-08", "PRESENT", 2017, "Attention Is All You Need", "Vaswani et al. (Google Brain)", "Scaled dot-product multi-head self-attention replacing recurrence", "Foundation of all agent reasoning & code synthesis"),
    ResearchPaperSpec("RP-09", "PRESENT", 2022, "FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness", "Tri Dao et al. (Stanford)", "Tiled online softmax SRAM fusion reducing HBM reads", "Stanford exact tiled attention kernel in V9B"),
    ResearchPaperSpec("RP-10", "PRESENT", 2022, "Constitutional AI: Harmlessness from AI Feedback", "Anthropic Research / Harvard-Stanford Alumni", "Principle-governed self-critique & safety boundaries", "SecurityGovernor & Ethical Defensive Guardrail"),
    ResearchPaperSpec("RP-11", "PRESENT", 2022, "Chinchilla Scaling & Inference Compute-Optimal Laws", "Hoffmann et al. (DeepMind)", "Token-to-parameter optimal compute allocation & margin modeling", "OmniRoute & AI Foundry model router"),
    ResearchPaperSpec("RP-12", "PRESENT", 2021, "Fourier Neural Operator for Parametric Partial Differential Equations", "Li et al. (Caltech)", "Resolution-invariant spectral operators for physical PDEs", "Caltech PDE & Aether physical risk twins"),
    ResearchPaperSpec("RP-13", "FUTURE", 2024, "Model Context Protocol (MCP) & Composable Tool Schemas", "Open Ecosystem Standard", "Standardized JSON-RPC 2.0 tools, resources & prompt discovery", "69-tool Omniverse MCP & omega-mcp stdio bridge"),
    ResearchPaperSpec("RP-14", "FUTURE", 2023, "Corrigibility & Safe Off-Switch Game Theory", "Hadfield-Menell / Russell (UC Berkeley CHAI)", "Agents remain deferential to human halt/approval switches", "V7B Off-Switch & PendingActionsQueue invariants"),
    ResearchPaperSpec("RP-15", "FUTURE", 2023, "Surface Code Quantum Error Correction Below Threshold", "Fowler / Google Quantum AI / ETH", "Topological stabilizer syndromes suppressing physical qubit errors", "OpenQASM 3.0 d=3..7 verifier in Polyglot/Hardware"),
    ResearchPaperSpec("RP-16", "FUTURE", 2024, "Formal Neuro-Symbolic AST Program Verification", "Oxford / CMU / Berkeley Systems", "Pairing LLM generation with deterministic AST/SQL formal proofs", "V10B AST VibeCodeAuditor & VerifiedSQL AST Firewall"),
)


def _m(
    mid: str,
    slug: str,
    name: str,
    buyer: str,
    unit: str,
    cost: float,
    sell: float,
    cac: float,
    ltv: float,
    payback: float,
    units_yr: int,
) -> GlobalMarketPricingSpec:
    margin_pct = round(((sell - cost) / sell) * 100.0, 2)
    return GlobalMarketPricingSpec(
        market_id=mid,
        slug=slug,
        market_name=name,
        buyer_persona=buyer,
        unit_label=unit,
        cost_price_usd=cost,
        selling_price_usd=sell,
        contribution_margin_pct=margin_pct,
        cac_usd=cac,
        ltv_usd=ltv,
        ltv_to_cac_ratio=round(ltv / cac, 2),
        payback_months=payback,
        theoretical_steady_state_units_yr=units_yr,
    )


GLOBAL_MARKETS_PRICING_20: tuple[GlobalMarketPricingSpec, ...] = (
    _m("MK-01", "ai_cloud_inference_gateway", "Global AI Inference & Token Router Cloud", "AI Engineering VPs, Frontier Startups", "Enterprise Cluster/mo", 420.0, 3_200.0, 4_200.0, 54_000.0, 1.5, 250_000),
    _m("MK-02", "enterprise_cyber_appsec", "Zero-Trust AppSec, AST & Merkle SBOM Shield", "CISOs, Regulated Banks, SaaS Security", "Org License/mo", 380.0, 3_800.0, 5_100.0, 68_400.0, 1.5, 180_000),
    _m("MK-03", "fintech_clearing_dpi_rails", "Cross-Border Payment Clearing & DPI Settlement", "Fintechs, PSPs, Global Treasuries", "Node Clearing/mo", 650.0, 4_800.0, 6_800.0, 86_400.0, 1.6, 140_000),
    _m("MK-04", "agentic_workflow_mcp_ops", "Autonomous Agentic Automation & MCP Operations", "Mid-Market Ops, BPO, Tech Teams", "Swarm Tenant/mo", 310.0, 2_500.0, 3_200.0, 45_000.0, 1.5, 320_000),
    _m("MK-05", "database_lakehouse_analytics", "Real-Time Lakehouse, WAL & Verified SQL BI", "Data Platform & Analytics Leads", "Workspace/mo", 450.0, 3_000.0, 4_000.0, 51_000.0, 1.6, 160_000),
    _m("MK-06", "cloud_finops_treasury_copilot", "Cloud FinOps, FX/LUT & CFO Treasury Copilot", "CFOs, Global Export SaaS Founders", "Finance Seat/mo", 220.0, 2_400.0, 2_800.0, 43_200.0, 1.3, 190_000),
    _m("MK-07", "clean_grid_energy_dispatch", "AI Microgrid, Tokamak & Energy Dispatch SaaS", "Utilities, Solar/Storage IPPs, Data Centers", "Substation Pod/mo", 700.0, 4_500.0, 7_500.0, 90_000.0, 2.0, 90_000),
    _m("MK-08", "climate_hazard_resilience_aether", "Geospatial Flood, Seismic & Insurance Risk API", "Insurers, Municipal Infra, Logistics", "Region Feed/mo", 340.0, 3_100.0, 4_400.0, 55_800.0, 1.6, 110_000),
    _m("MK-09", "healthcare_privacy_diagnostics", "Privacy-Preserving Hospital & Clinical AI Ops", "Hospital Networks, HealthTech", "Clinic Hub/mo", 580.0, 4_200.0, 6_500.0, 79_800.0, 1.8, 125_000),
    _m("MK-10", "semiconductor_eda_rtl_verifier", "RISC-V, SystemVerilog RTL & Formal Verification", "Fabless Chip Designers, AI Silicon Teams", "RTL Core/mo", 850.0, 5_500.0, 8_200.0, 110_000.0, 1.7, 65_000),
    _m("MK-11", "quantitative_risk_portfolio_os", "Black-Litterman & BSM Institutional Risk Engine", "Asset Managers, Quant Funds, Family Offices", "Desk License/mo", 750.0, 6_000.0, 9_500.0, 120_000.0, 1.8, 70_000),
    _m("MK-12", "global_b2b_dev_productivity", "Spec-Driven Vibe Coding & Self-Healing CI Cloud", "CTOs, Software Factories, Agencies", "Team Org/mo", 260.0, 2_200.0, 2_600.0, 39_600.0, 1.3, 400_000),
    _m("MK-13", "legal_compliance_contract_ai", "Global MSA, GDPR/DPDP & S-1/DRHP Compliance OS", "General Counsel, Corporate Secretaries", "Entity Suite/mo", 290.0, 2_800.0, 3_500.0, 50_400.0, 1.4, 150_000),
    _m("MK-14", "supply_chain_qcomm_twin", "10-Min Quick-Commerce & Global Logistics SLA Twin", "Retailers, Q-Comm Platforms, 3PLs", "Network Zone/mo", 390.0, 2_900.0, 4_100.0, 52_200.0, 1.6, 130_000),
    _m("MK-15", "biotech_molecular_compute", "Protein, Chemistry & Clinical Trial Compute Cloud", "Biopharma R&D, CROs", "Compute Lab/mo", 900.0, 5_200.0, 8_400.0, 104_000.0, 1.9, 60_000),
    _m("MK-16", "university_deeptech_ed_cloud", "Global University Labs & Technical Career OS", "Universities, Enterprises, Bootcamps", "Campus Tenant/mo", 250.0, 2_000.0, 2_500.0, 36_000.0, 1.4, 210_000),
    _m("MK-17", "telecom_edge_quic_fabric", "Zero-Loss Edge Routing, CDN & PBFT Telecom Mesh", "Carriers, Edge Cloud Operators", "Edge POP/mo", 510.0, 3_600.0, 5_300.0, 64_800.0, 1.7, 95_000),
    _m("MK-18", "aerospace_rtos_cislunar", "Deterministic RTOS & Satellite Telemetry Ops", "Aerospace, Defense Contractors, Robotics", "Fleet Channel/mo", 980.0, 6_500.0, 10_500.0, 130_000.0, 1.9, 45_000),
    _m("MK-19", "cross_border_agency_growth", "Productized Global B2B Agency & ROI Factory", "B2B Agencies, Global SMEs", "Client Pod/mo", 210.0, 1_900.0, 2_200.0, 34_200.0, 1.3, 280_000),
    _m("MK-20", "quantum_pqc_infrastructure", "Post-Quantum Cryptography & Error-Corrected QC API", "Sovereign Clouds, Banking Core Security", "PQC Cluster/mo", 820.0, 5_400.0, 8_800.0, 108_000.0, 1.9, 55_000),
)


def list_global_paperwork_corpus() -> tuple[PaperworkInstrument, ...]:
    """Return all 18 global institutional paperwork instruments spanning Past, Present, and Future."""
    return GLOBAL_PAPERWORK_CORPUS_18


def list_research_papers_corpus() -> tuple[ResearchPaperSpec, ...]:
    """Return all 16 foundational and frontier research papers mapped to running kernels."""
    return RESEARCH_PAPERS_16


def list_global_markets_pricing() -> tuple[GlobalMarketPricingSpec, ...]:
    """Return all 20 global market pricing schedules with cost price vs selling price economics."""
    return GLOBAL_MARKETS_PRICING_20
