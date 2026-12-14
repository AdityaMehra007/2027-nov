"""World Knowledge Ontology (10 Civilization Domains, 12 Global Hubs & 7 Tycoon Tiers)."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class WorldCivilizationDomain:
    """Global sector/knowledge pillar uniting macro dynamics, bottlenecks, buyers & leverage."""

    domain_id: str
    name: str
    global_market_scale_usd_t: float
    core_bottleneck: str
    economic_buyer: str
    defensible_moat: str
    india_global_edge: str
    key_metrics: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class GlobalHubSpec:
    """Major world career & company formation hub anchored to real tax/regulatory rules."""

    hub_id: str
    city: str
    jurisdiction_code: str
    currency: str
    dominant_industries: str
    career_entry_strategy: str
    business_entity_strategy: str
    effective_corporate_tax_pct: float
    ppp_leverage_ratio: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class TycoonTierSpec:
    """One rung in the official 7-tier Business Tycoon compounding ladder."""

    tier_id: str
    title: str
    daily_net_profit_band_inr: str
    monthly_net_profit_band_inr: str
    operating_vehicle: str
    primary_moat: str
    team_architecture: str
    hitl_required_above_usd: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


WORLD_CIVILIZATION_DOMAINS_10: tuple[WorldCivilizationDomain, ...] = (
    WorldCivilizationDomain(
        domain_id="W01_GEOPOLITICS_LAW",
        name="Geopolitics, Sovereign Law & Cross-Border Trade",
        global_market_scale_usd_t=110.0,
        core_bottleneck="Fragmented customs compliance, sanctions screening (OFAC/EU), DPDP/GDPR & transfer pricing delays",
        economic_buyer="General Counsel, Chief Compliance Officer, VP Global Operations",
        defensible_moat="Deterministic jurisdictional policy graphs with tamper-evident audit chains",
        india_global_edge="Bengaluru/Mumbai GCC compliance ops serving US/EU/UK/ME corridors at 60-70% lower delivery cost",
        key_metrics=("DTAA WHT%", "Audit Exception Rate", "LUT Export 0% GST Coverage"),
    ),
    WorldCivilizationDomain(
        domain_id="W02_MACRO_FX_BANKS",
        name="Global Macro, Central Banks, FX & Capital Markets",
        global_market_scale_usd_t=480.0,
        core_bottleneck="Legacy T+1/T+2 reconciliation lag, FX spread leakage, treasury liquidity forecasting error",
        economic_buyer="CFO, Corporate Treasurer, Managing Director Markets",
        defensible_moat="Causal backtesting, Double-Entry minor-unit ledgers, LCR/Basel III compliance telemetry",
        india_global_edge="GIFT City IFSC + Bengaluru FinTech quant engineering hubs powering global banking GCCs",
        key_metrics=("LCR %", "Spread Captured bps", "Reconciled Cash vs Pipeline Ratio"),
    ),
    WorldCivilizationDomain(
        domain_id="W03_COMPUTE_ENERGY",
        name="Compute Silicon, Data Centers & Planetary Energy Grids",
        global_market_scale_usd_t=18.5,
        core_bottleneck="Grid interconnect queues, GPU cluster thermal throttling, FinOps unit cost explosion",
        economic_buyer="VP Infrastructure, Cloud FinOps Lead, Utility Grid Operator",
        defensible_moat="Dynamic workload routing + QAOA dispatch + causal SLA telemetry",
        india_global_edge="Token cost routing (Flash vs Frontier models) cutting AI inference spend 60-85%",
        key_metrics=("Cost per 1M Tokens", "GPU Utilization %", "PUE & Grid Latency"),
    ),
    WorldCivilizationDomain(
        domain_id="W04_AI_AGENT_SWARMS",
        name="Foundation Models, Agentic Workflows & Enterprise Eval",
        global_market_scale_usd_t=9.2,
        core_bottleneck="Unbounded hallucinations, prompt injection, non-deterministic tool calls, zero replayability",
        economic_buyer="VP Engineering, Chief AI Officer, Product Ops Head",
        defensible_moat="AST SQL firewalls, Citation-grounded HybridRAG, Durable checkpoints & OWASP red-teaming",
        india_global_edge="Forward Deployed Engineers shipping audited workflow pipelines inside client VPCs",
        key_metrics=("Recall@5 %", "SQL Block Rate 100%", "Crash Re-Execution == 0"),
    ),
    WorldCivilizationDomain(
        domain_id="W05_ENTERPRISE_SAAS",
        name="Enterprise Software, Vertical SaaS & Systems of Record",
        global_market_scale_usd_t=14.4,
        core_bottleneck="Seat-license bloat, manual CSV ETL toil, disconnected CRM/ERP/billing silos",
        economic_buyer="COO, VP RevOps, Controller, Mid-Market Founder",
        defensible_moat="Turnkey micro-SaaS vertical templates with native Razorpay/Stripe webhooks & low churn",
        india_global_edge="Global PLG exports under LUT ($49-$499/mo) earning high-margin USD/EUR recurring revenue",
        key_metrics=("NDR %", "LTV:CAC Ratio", "CAC Payback Months"),
    ),
    WorldCivilizationDomain(
        domain_id="W06_FINTECH_PAYMENTS",
        name="FinTech, Real-Time Rails (UPI/FedNow), Lending & Underwriting",
        global_market_scale_usd_t=16.8,
        core_bottleneck="Credit NPA slippage, invoice fraud, delayed vendor settlement, chargeback disputes",
        economic_buyer="Chief Risk Officer, Head of Payments, NBFC Credit Committee",
        defensible_moat="PD/LGD logistic scorecards, HMAC signed webhooks & idempotent clearing ledgers",
        india_global_edge="NPCI UPI/Account Aggregator APIs combined with international card/wire settlement bridges",
        key_metrics=("AUC-ROC", "NPA Delta bps", "Authorization Rate %"),
    ),
    WorldCivilizationDomain(
        domain_id="W07_SUPPLY_CHAIN_TRADE",
        name="Supply Chain, Dark Stores, Freight & Inventory Economics",
        global_market_scale_usd_t=32.0,
        core_bottleneck="Bullwhip distortions, deadstock working capital traps, freight invoice discrepancies",
        economic_buyer="VP Supply Chain, COO, Plant Director, E-Commerce Merchandising Lead",
        defensible_moat="ABC-XYZ EOQ safety stock solvers, M/M/1 bottleneck queue analytics & 3-way invoice match",
        india_global_edge="10-minute dark-store fulfillment twins & global maritime/freight reconciliation bots",
        key_metrics=("Cash Conversion Cycle Days", "OTIF %", "Inventory Turns"),
    ),
    WorldCivilizationDomain(
        domain_id="W08_BIO_HEALTH",
        name="Biotech, Clinical Ops, Revenue Cycle & Diagnostics",
        global_market_scale_usd_t=19.6,
        core_bottleneck="Prior-authorization denials, clinical trial patient matching friction, EDI-837 claim coding errors",
        economic_buyer="Hospital CFO, VP Clinical Operations, RCM Director",
        defensible_moat="HIPAA/DPDP zero-egress redaction pipelines with verifiable CPT/ICD-10 scrubbers",
        india_global_edge="Bengaluru/Hyderabad GCC biopharma data engineering & US/EU RCM automation services",
        key_metrics=("Clean Claim Rate %", "Days in A/R", "Denial Recovery $"),
    ),
    WorldCivilizationDomain(
        domain_id="W09_CYBER_RESILIENCE",
        name="Cybersecurity, AppSec, PBFT Mesh & Climate Resilience",
        global_market_scale_usd_t=8.9,
        core_bottleneck="SOC alert fatigue, cross-tenant RBAC leaks, secret sprawl, supply disruption under flood/heat events",
        economic_buyer="CISO, VP Platform Security, Insurer Chief Underwriter",
        defensible_moat="Authorized defensive RBAC sandboxes, PBFT quorum consensus & SAR geospatial risk indices",
        india_global_edge="24/7 managed AppSec/Eval red-team monitoring + municipal/enterprise climate resilience APIs",
        key_metrics=("MTTD / MTTR", "Cross-Tenant Leak == 0", "PBFT Quorum Uptime %"),
    ),
    WorldCivilizationDomain(
        domain_id="W10_HUMAN_CAPITAL",
        name="Human Capital, Elite Universities, GCCs & Career Compounding",
        global_market_scale_usd_t=24.0,
        core_bottleneck="Credential vs skill mismatch, generic ATS resumes, opaque prerequisite gates for MS/MBA/Quant",
        economic_buyer="Talent Acquisition VPs, GCC Site Leaders, Founders, Upskilling Professionals",
        defensible_moat="Personal Truth Layer + verifiable code/Excel/SQL/PDF proof-of-work + honest bridge plans",
        india_global_edge="Global hiring arbitrages: earning Bengaluru/India FinOps/FDE base while building global equity",
        key_metrics=("Interview Conversion %", "Verified Artifact Count", "Savings Rate %"),
    ),
)


GLOBAL_HUBS_12: tuple[GlobalHubSpec, ...] = (
    GlobalHubSpec("BLR", "Bengaluru, India", "INDIA", "INR", "AI Engineering, SaaS, FinTech, Global GCCs", "Target FinOps / FDE / BizOps at high-growth GCCs & unicorns", "Sole Prop 44ADA -> Pvt Ltd (115BAA) + GST LUT 0% exports", 25.17, 3.40),
    GlobalHubSpec("BOM", "Mumbai, India", "INDIA", "INR", "Investment Banking, NBFC Credit, Capital Markets", "Target FP&A, Risk Analytics & BFSI Product roles", "BFSI B2B compliance & treasury automation retainers", 25.17, 3.20),
    GlobalHubSpec("GIFT", "GIFT City IFSC, India", "INDIA", "USD/INR", "Offshore Banking, Cross-Border Funds, Aircraft/Ship Leasing", "International finance & IFSC treasury operations roles", "IFSC global export / fund structuring via CA/CS counsel", 15.00, 3.10),
    GlobalHubSpec("NYC", "New York, USA", "US", "USD", "Institutional Finance, Enterprise SaaS, Media/AdTech", "Remote contractor / global FDE or US Master's bridge + OPT", "US Delaware C-Corp / Single-Member LLC exporting B2B AI", 21.00, 1.00),
    GlobalHubSpec("SFO", "San Francisco / Bay Area, USA", "US", "USD", "Frontier AI, Developer Tools, Venture Capital", "Build public-repo benchmarks & forward-deployed pilots", "US enterprise design partnerships ($3k-$15k/mo pilots)", 21.00, 1.00),
    GlobalHubSpec("LON", "London, UK", "UK", "GBP", "Global FX Clearing, Insurance (Lloyd's), RegTech", "UK FinOps/Analytics GCC feeder tracks & skilled sponsorships", "UK B2B RegTech & CFO reporting automation contracts", 25.00, 1.08),
    GlobalHubSpec("SGP", "Singapore", "SINGAPORE", "SGD", "ASEAN Treasury, Maritime Trade, Wealth Management", "APAC RevOps, Trade Analytics & FinTech partnerships", "SG HoldCo / ASEAN zero-WHT treaty regional billing hub", 17.00, 1.17),
    GlobalHubSpec("DXB", "Dubai (DIFC / ADGM), UAE", "UAE", "AED", "Cross-Border Trade, Wealth, Real Estate, sovereign Capital", "GCC AI & Ops Consulting + FinTech advisory roles", "Free-zone export entity for MENA mid-market retainers", 9.00, 1.35),
    GlobalHubSpec("TYO", "Tokyo, Japan", "JAPAN", "JPY", "Industrial Robotics, Precision SCM, Legacy Modernization", "Enterprise ERP modernization & supply chain analytics", "B2B factory/ERP workflow automation licensing", 23.20, 1.30),
    GlobalHubSpec("ZRH", "Zurich, Switzerland", "EU", "CHF", "Private Banking, Pharma, Cryogenic/DeepTech", "Quantitative risk & enterprise compliance engineering", "High-margin regulated AI governance & data pipelines", 19.70, 0.90),
    GlobalHubSpec("FRA", "Frankfurt, Germany", "EU", "EUR", "Industrial Manufacturing, ECB Banking, EU AI Act Compliance", "EU Supply Chain Analytics & ESG/CBAM compliance roles", "EU AI Act & CBAM carbon reporting SaaS for exporters", 23.50, 1.06),
    GlobalHubSpec("RUH", "Riyadh, Saudi Arabia", "UAE", "SAR", "Sovereign Infrastructure, Energy Transition, Mega-Logistics", "Program Controls, FinOps & Smart Logistics PM roles", "Cross-border consulting & logistics optimization", 20.00, 1.45),
)


TYCOON_PROGRESSION_LADDER_7: tuple[TycoonTierSpec, ...] = (
    TycoonTierSpec(
        tier_id="T1_SOLO_OPERATOR",
        title="Tier 1: Solo Operator & Dual-Track Earner",
        daily_net_profit_band_inr="₹100 - ₹2,500 / day",
        monthly_net_profit_band_inr="₹3,000 - ₹75,000 / month",
        operating_vehicle="Salaried Role + Individual Freelance (Sec 44ADA eligibility <= ₹75L receipts)",
        primary_moat="Speed of delivery using verified Python/Excel/SQL/n8n assets",
        team_architecture="1 Founder + 25 AgentOS Helpers (Human-in-the-Loop)",
        hitl_required_above_usd=500.0,
    ),
    TycoonTierSpec(
        tier_id="T2_PRODUCTIZED_AGENCY",
        title="Tier 2: Productized B2B AI & FinOps Agency",
        daily_net_profit_band_inr="₹2,500 - ₹10,000 / day",
        monthly_net_profit_band_inr="₹75,000 - ₹3,00,000 / month",
        operating_vehicle="Registered Proprietorship / Partnership + GST LUT (0% Exports)",
        primary_moat="Fixed-scope bottleneck audits converted to ₹25k-₹75k/mo retainers",
        team_architecture="Founder Architect + Autonomous Hunting/Audit Swarm + Contract QA",
        hitl_required_above_usd=2_500.0,
    ),
    TycoonTierSpec(
        tier_id="T3_MICRO_SAAS_PORTFOLIO",
        title="Tier 3: Multi-Product Micro-SaaS & Automation Portfolio",
        daily_net_profit_band_inr="₹10,000 - ₹25,000 / day",
        monthly_net_profit_band_inr="₹3,00,000 - ₹7,50,000 / month",
        operating_vehicle="India Pvt Ltd (Sec 115BAA 25.168%) + Recurring UPI/Stripe Subscriptions",
        primary_moat="Low-churn B2B workflow software + programmatic SEO acquisition engine",
        team_architecture="3-5 Niche SaaS Apps + 60 Automated n8n Pipelines + On-Call Monitor",
        hitl_required_above_usd=5_000.0,
    ),
    TycoonTierSpec(
        tier_id="T4_GLOBAL_EXPORT_ENTITY",
        title="Tier 4: Global B2B Export Engine ($ USD / € EUR Revenue)",
        daily_net_profit_band_inr="₹25,000 - ₹1,00,000 / day",
        monthly_net_profit_band_inr="₹7,50,000 - ₹30,00,000 / month",
        operating_vehicle="India Pvt Ltd Export Engine (+ Optional US/SG Entity via FEMA ODI counsel)",
        primary_moat="3.4x PPP arbitrage (Bengaluru delivery cost vs US/UK/EU Enterprise WTP)",
        team_architecture="Small Senior Delivery Pod + 8-Agent Swarm + 24/7 SLA Telemetry",
        hitl_required_above_usd=10_000.0,
    ),
    TycoonTierSpec(
        tier_id="T5_VENTURE_HOLDCO",
        title="Tier 5: Cashflow HoldCo & Vertical SaaS Acquirer",
        daily_net_profit_band_inr="₹1,00,000 - ₹5,00,000 / day",
        monthly_net_profit_band_inr="₹30,00,000 - ₹1,50,00,000 / month",
        operating_vehicle="Multi-Product Operating HoldCo allocating Reconciled Free Cashflow",
        primary_moat="Capital allocation discipline (buying & automating cash-flowing B2B niches)",
        team_architecture="GM per vertical + Shared Finance/Legal/SecurityGovernor Plane",
        hitl_required_above_usd=10_000.0,
    ),
    TycoonTierSpec(
        tier_id="T6_INSTITUTIONAL_MEGACORP",
        title="Tier 6: Multi-Jurisdiction Institutional Platform",
        daily_net_profit_band_inr="₹5,00,000 - ₹25,00,000 / day",
        monthly_net_profit_band_inr="₹1.5 Cr - ₹7.5 Cr / month",
        operating_vehicle="Audited Multi-Corridor Group (India, US, EU, SG, UAE) with SOX/DPDP controls",
        primary_moat="Embedded enterprise data network effects + VerifiedSQL/RAG trust moat",
        team_architecture="Department Heads across 20 Divisions + Red-Team Governance Board",
        hitl_required_above_usd=10_000.0,
    ),
    TycoonTierSpec(
        tier_id="T7_SOVEREIGN_CONGLOMERATE",
        title="Tier 7: Planetary Dual-Core Conglomerate (Compounding Sovereign Capital)",
        daily_net_profit_band_inr="₹25,00,000+ / day (Multi-Decade Compounding Target)",
        monthly_net_profit_band_inr="₹7.5 Cr+ / month (Audited Settled EBITDA Target)",
        operating_vehicle="Perpetual HoldCo + Treasury T-Bills + Deep-Tech IP + Resilient Infrastructure",
        primary_moat="Zero-ruin treasury diversification + multi-generational IP & real assets",
        team_architecture="Autonomous Core Alpha/Beta Fabric + Human Board & Air-Gapped Multisig",
        hitl_required_above_usd=10_000.0,
    ),
)
