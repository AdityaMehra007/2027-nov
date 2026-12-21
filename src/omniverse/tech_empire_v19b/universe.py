"""Canonical Catalog: 24 Past/Present/Future Projects, 18 GCC/MNC/Startup Archetypes & 12 Core Tech Engines (ADR-0026)."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class FlagshipProjectSpec:
    """A foundational, hyperscale, or frontier software/systems project."""

    project_id: str
    era: str  # PAST | PRESENT | FUTURE
    domain: str
    name: str
    primary_language_stack: str
    architecture_pattern: str
    key_invariant: str
    enterprise_moat: str
    complexity_tier: str  # L1_CORE | L2_SCALE | L3_FRONTIER


@dataclass(frozen=True)
class OrgArchetypeSpec:
    """Operating-system blueprint for a GCC, MNC, or high-velocity Startup archetype."""

    org_id: str
    org_type: str  # GCC | MNC | STARTUP
    name: str
    primary_mandate: str
    core_teams: str
    north_star_kpi: str
    revenue_or_value_model: str
    automation_lever: str


@dataclass(frozen=True)
class CoreCompanyEngineSpec:
    """One of the 12 core platform engines powering a global tech company."""

    engine_id: str
    layer: str
    name: str
    responsibility: str
    reliability_target: str
    security_control: str


FLAGSHIP_PROJECTS_24: tuple[FlagshipProjectSpec, ...] = (
    # PAST (8 foundational computing systems)
    FlagshipProjectSpec(
        "EMP-01", "PAST", "STORAGE", "ACID Relational Storage & B+Tree Database Engine",
        "Rust / C / Python", "WAL + Buffer Pool + MVCC Transactions",
        "Durability via fsync WAL before commit ack", "System-of-record lock-in & predictable SQL", "L1_CORE",
    ),
    FlagshipProjectSpec(
        "EMP-02", "PAST", "DISTRIBUTED", "Fault-Tolerant Consensus Engine (Raft / PBFT)",
        "Go / Rust", "Leader Election + Replicated State Machine",
        "Safety under minority node crash or partition", "High-availability control-plane backbone", "L1_CORE",
    ),
    FlagshipProjectSpec(
        "EMP-03", "PAST", "OPERATING_SYSTEM", "POSIX Microkernel, Scheduler & Virtual Memory Sim",
        "C / Rust / Python", "Preemptive Process Table + Paging + IPC",
        "Strict user/kernel isolation boundary", "Execution substrate for every workload", "L1_CORE",
    ),
    FlagshipProjectSpec(
        "EMP-04", "PAST", "NETWORKING", "TCP/IP Packet Router, DNS & Reliable Transport Stack",
        "C / Go / Python", "Sliding Window + Congestion Control + Routing Table",
        "Ordered delivery with bounded retransmission", "Zero-dependency global connectivity", "L1_CORE",
    ),
    FlagshipProjectSpec(
        "EMP-05", "PAST", "COMPILERS", "Lexer, AST, Bytecode VM & Optimizing Compiler IR",
        "Rust / Python / TypeScript", "SSA Form + Constant Folding + Stack/Register VM",
        "Semantic equivalence across optimization passes", "Language ecosystem & runtime speed", "L1_CORE",
    ),
    FlagshipProjectSpec(
        "EMP-06", "PAST", "SEARCH", "Inverted Index, BM25 Ranking & FTS5 Search Engine",
        "Rust / Python / SQLite", "Sharded Posting Lists + Tokenization + Scoring",
        "Deterministic query recall & sub-20ms p95", "Instant knowledge & catalog discovery", "L1_CORE",
    ),
    FlagshipProjectSpec(
        "EMP-07", "PAST", "DEVTOOLS", "Content-Addressable VCS DAG & Object Store",
        "Rust / Go / Python", "SHA-256 Merkle DAG + Packfiles + Three-Way Merge",
        "Immutable history with cryptographic integrity", "Developer collaboration & CI/CD trust", "L1_CORE",
    ),
    FlagshipProjectSpec(
        "EMP-08", "PAST", "STREAMING", "Append-Only Distributed Commit Log & Message Broker",
        "Go / Rust / Python", "Partitioned Offsets + Consumer Groups + Compaction",
        "At-least-once delivery with idempotent replay", "Decoupled async event backbone", "L1_CORE",
    ),
    # PRESENT (8 hyperscale cloud, AI & enterprise engines)
    FlagshipProjectSpec(
        "EMP-09", "PRESENT", "CLOUD_SAAS", "Multi-Tenant SaaS Control Plane & Tenant Isolation",
        "Python / FastAPI / TypeScript", "RBAC + Tenant-Scoped DB + Rate Limits + Quota",
        "Zero cross-tenant data leakage", "Enterprise readiness & repeatable ARR", "L2_SCALE",
    ),
    FlagshipProjectSpec(
        "EMP-10", "PRESENT", "AI_INFRA", "Multi-Provider LLM Inference Gateway & Router",
        "Python / Go / Rust", "Latency/Cost Routing + Fallback + Token Budgets",
        "Strict gross-margin & PII redaction gates", "Model-agnostic AI resilience", "L2_SCALE",
    ),
    FlagshipProjectSpec(
        "EMP-11", "PRESENT", "DATA_PLATFORM", "Real-Time Streaming Lakehouse & Feature Engine",
        "Python / DuckDB / SQL", "Bronze/Silver/Gold Medallion + Incremental CDC",
        "Point-in-time correctness without skew", "Compounding proprietary data moat", "L2_SCALE",
    ),
    FlagshipProjectSpec(
        "EMP-12", "PRESENT", "SECURITY", "Zero-Trust Secrets, KMS & Policy Enforcement Fabric",
        "Go / Rust / Python", "Short-Lived Leases + Envelope Encryption + Audit Log",
        "No plaintext secrets in code or logs", "Enterprise compliance & SOC2 trust", "L2_SCALE",
    ),
    FlagshipProjectSpec(
        "EMP-13", "PRESENT", "AI_APPS", "Hybrid Vector + FTS5 RAG & Citation Grounding Engine",
        "Python / SQLite / TypeScript", "Dense + BM25 RRF + Injection Firewall",
        "Zero ungrounded hallucinations on cited facts", "High-trust enterprise knowledge copilot", "L2_SCALE",
    ),
    FlagshipProjectSpec(
        "EMP-14", "PRESENT", "EDGE_SECURITY", "Programmable Edge CDN, API Gateway & WAF Proxy",
        "Rust / Go / TypeScript", "Token Bucket + TLS Termination + Circuit Breaker",
        "Sub-50ms edge protection under burst load", "Global uptime & DDoS resilience", "L2_SCALE",
    ),
    FlagshipProjectSpec(
        "EMP-15", "PRESENT", "FINOPS", "Usage-Based Metering, Billing & Double-Entry Ledger",
        "Python / Go / SQL", "Immutable Journal + Cash-vs-Pipeline Separation",
        "Debit == Credit with zero rounding drift", "Accurate revenue & audit-grade cashflow", "L2_SCALE",
    ),
    FlagshipProjectSpec(
        "EMP-16", "PRESENT", "OBSERVABILITY", "Distributed Tracing, Metrics & SLO Burn-Rate Engine",
        "Go / Python / TypeScript", "Trace Context Propagation + Anomaly Alerts",
        "Actionable p99 latency & error budget visibility", "Predictable SRE ops & low MTTR", "L2_SCALE",
    ),
    # FUTURE (8 frontier autonomous, cryptographic & sovereign systems)
    FlagshipProjectSpec(
        "EMP-17", "FUTURE", "AUTONOMY", "Autonomous Multi-Agent OS Kernel & HITL Governor",
        "Python / Rust / TypeScript", "Tool Registry + Memory Graph + PendingActionsQueue",
        "No high-risk external action without HITL approval", "Safe force-multiplier workforce", "L3_FRONTIER",
    ),
    FlagshipProjectSpec(
        "EMP-18", "FUTURE", "CRYPTOGRAPHY", "Verifiable Zero-Knowledge Compliance & Audit Ledger",
        "Rust / Python", "Hash-Chained Commitments + Selective Disclosure",
        "Proof of compliance without exposing raw secrets", "Trustless cross-org enterprise audits", "L3_FRONTIER",
    ),
    FlagshipProjectSpec(
        "EMP-19", "FUTURE", "EDGE_COMPUTE", "Federated Edge-to-Cloud Compute Mesh & Scheduler",
        "Rust / Go / WASM", "Workload Placement + Sandboxed WASM Runtime",
        "Deterministic tenant sandbox isolation at edge", "Low-latency global AI & IoT fabric", "L3_FRONTIER",
    ),
    FlagshipProjectSpec(
        "EMP-20", "FUTURE", "POST_QUANTUM", "Post-Quantum Cryptography (PQC) Hybrid Transport",
        "Rust / C / Python", "Classical + Lattice KEM Agility Abstraction",
        "Crypto-agility without protocol downtime", "Harvest-now-decrypt-later immunity", "L3_FRONTIER",
    ),
    FlagshipProjectSpec(
        "EMP-21", "FUTURE", "RESILIENCE", "Self-Healing Chaos Engineering & SRE Digital Twin",
        "Python / Go", "Fault Injection + Checkpoint Recovery + DLQ Replay",
        "Zero silent error swallowing across retries", "Near-zero downtime self-recovery", "L3_FRONTIER",
    ),
    FlagshipProjectSpec(
        "EMP-22", "FUTURE", "SIMULATION", "Planetary Supply-Chain, Energy & Grid Digital Twin",
        "Python / Rust / DuckDB", "Stochastic Discrete-Event + Hazard Scoring",
        "Reproducible seeded Monte Carlo scenarios", "Anticipatory risk & logistics alpha", "L3_FRONTIER",
    ),
    FlagshipProjectSpec(
        "EMP-23", "FUTURE", "SUSTAINABILITY", "Carbon-Aware & Spot-Aware Global Compute Scheduler",
        "Go / Python", "Grid-Intensity Routing + Preemptible Checkpoints",
        "SLA latency ceiling respected before carbon shift", "Lower cloud cost & verifiable ESG", "L3_FRONTIER",
    ),
    FlagshipProjectSpec(
        "EMP-24", "FUTURE", "PERSONAL_AI", "Sovereign Local-First Personal & Enterprise AI OS",
        "Python / Rust / TypeScript", "Encrypted Local Vault + MCP Bridge + Offline Sync",
        "User owns keys, weights, history & policies", "Permanent compounding cognitive capital", "L3_FRONTIER",
    ),
)


GCC_MNC_STARTUP_ARCHETYPES_18: tuple[OrgArchetypeSpec, ...] = (
    # 6 GCC (Global Capability Center) Archetypes
    OrgArchetypeSpec(
        "ORG-01", "GCC", "Platform Engineering & Internal DevEx CoE",
        "Standardize golden paths, CI/CD templates, and self-service cloud infra across global BU teams.",
        "IDP Team, SRE Core, Cloud Landing Zone, FinOps Guild",
        "Lead time to prod < 1h; platform adoption > 80%",
        "Internal cost-savings & developer velocity multiplier", "Internal Developer Portal + IaC Modules",
    ),
    OrgArchetypeSpec(
        "ORG-02", "GCC", "Applied AI/ML & Model Evaluation Hub",
        "Build domain copilots, RAG pipelines, eval harnesses, and safe model governance for the parent MNC.",
        "ML Platform, Eval Red-Team, Prompt/Agent Ops, Data Labeling",
        "Golden eval pass rate >= 95%; cost/1k tokens down 40%",
        "Operational productivity & product differentiation", "Automated Eval Harness + AI Gateway",
    ),
    OrgArchetypeSpec(
        "ORG-03", "GCC", "Global Cyber Defense, SOC & AppSec Fusion Center",
        "24/7 threat detection, SBOM verification, SAST/DAST gating, and zero-trust identity rollout.",
        "SOC Tier 1-3, AppSec Champions, IAM Team, Threat Intel",
        "MTTD < 5m; MTTR < 30m; 0 critical unpatched CVEs",
        "Avoided breach loss & regulatory license to operate", "SOAR Playbooks + Merkle SBOM Gate",
    ),
    OrgArchetypeSpec(
        "ORG-04", "GCC", "Cloud Reliability, FinOps & Chaos Engineering Center",
        "Own multi-region DR drills, Kubernetes rightsizing, unit-cost telemetry, and SLO error budgets.",
        "SRE Reliability, FinOps Analysts, Capacity Eng, DR Leads",
        "99.99% Tier-0 availability; cloud waste < 12%",
        "Direct infrastructure gross-margin expansion", "Automated Rightsizing + Chaos Drills",
    ),
    OrgArchetypeSpec(
        "ORG-05", "GCC", "Enterprise Data Mesh & Analytics Factory",
        "Unify ERP, CRM, and product telemetry into governed real-time data products for executive BI.",
        "Data Eng, Analytics Eng, Data Quality, Governance Steward",
        "Freshness SLA < 5m; schema contract breakages = 0",
        "Faster pricing, inventory & retention decisions", "dbt/CDC Pipelines + Data Contracts",
    ),
    OrgArchetypeSpec(
        "ORG-06", "GCC", "Core Payments, Billing & ERP Modernization Hub",
        "Decompose legacy monoliths into idempotent double-entry microservices with full audit trails.",
        "Core Ledger, Recon Team, API Migration, Compliance QA",
        "Reconciliation variance = 0.00; zero double-charges",
        "Working-capital velocity & audit cost reduction", "Strangler Fig + Shadow Ledger Testing",
    ),
    # 6 MNC (Hyperscale Multinational) Archetypes
    OrgArchetypeSpec(
        "ORG-07", "MNC", "Hyperscale Cloud & Compute Infrastructure Giant",
        "Operate multi-region compute, storage, networking, and managed AI APIs at global scale.",
        "Control Plane, Data Plane, Hardware Co-Design, Global SRE",
        "Global uptime >= 99.995%; capex payback < 24 months",
        "Usage-based IaaS/PaaS subscriptions & commits", "Custom Control Planes + Autonomous Failover",
    ),
    OrgArchetypeSpec(
        "ORG-08", "MNC", "Global Enterprise ERP & System-of-Record Leader",
        "Power finance, HR, supply chain, and compliance workflows for Fortune 5000 enterprises.",
        "Core Workflow, Extension SDK, Enterprise Security, SI Partners",
        "Net Revenue Retention > 120%; gross churn < 3%",
        "Multi-year seat + platform expansion contracts", "Metadata-Driven Low-Code + Partner Ecosystem",
    ),
    OrgArchetypeSpec(
        "ORG-09", "MNC", "Semiconductor, Edge Silicon & Systems Infrastructure",
        "Design high-efficiency compute accelerators, firmware, compilers, and runtime SDKs.",
        "Arch/RTL, Compiler/Kernel, Verification, Developer Ecosystem",
        "Perf/Watt frontier; silicon bug escapes = 0",
        "Hardware margin + software compiler lock-in", "Automated RTL Sim + Kernel Fusion Libraries",
    ),
    OrgArchetypeSpec(
        "ORG-10", "MNC", "Global Fintech, FX & Settlement Network",
        "Clear high-throughput cross-border payments with real-time fraud scoring and compliance.",
        "Payments Rail, Risk/AML, Treasury Ops, Partner Banking",
        "Auth rate > 99.2%; fraud bps < 5; p99 < 150ms",
        "Take rate + FX spread + SaaS risk APIs", "Real-Time Graph Fraud + Idempotent Rails",
    ),
    OrgArchetypeSpec(
        "ORG-11", "MNC", "Developer Platform, API & Open-Source Ecosystem Giant",
        "Deliver APIs, repos, CI/CD, observability, and collaboration tools trusted by millions of devs.",
        "Core Runtime, DevRel, Security Trust, Enterprise Sales",
        "Weekly Active Devs growth; free-to-enterprise conversion",
        "PLG bottom-up adoption -> enterprise governance tier", "Self-Serve CLI + Marketplace Plugins",
    ),
    OrgArchetypeSpec(
        "ORG-12", "MNC", "Frontier AI Research Lab & Compute Foundry",
        "Advance foundation models, alignment safety, inference kernels, and enterprise agent APIs.",
        "Pre/Post-Training, Safety/Red-Team, Systems Kernels, API Product",
        "Eval frontier lead; safety refusal precision > 99%",
        "Token API metering + sovereign enterprise licenses", "Synthetic Eval Loops + Speculative Decoding",
    ),
    # 6 Startup (High-Velocity Venture) Archetypes
    OrgArchetypeSpec(
        "ORG-13", "STARTUP", "AI-Native Vertical SaaS Wedge",
        "Own a painful B2B workflow end-to-end with autonomous drafting and human-approved execution.",
        "Founder-Led Eng, Domain Expert, Design Partner GTM",
        "Payback < 6 months; weekly workflow completion > 85%",
        "Per-seat + outcome-tiered B2B subscription", "HITL Agent Workflows + Deep Integrations",
    ),
    OrgArchetypeSpec(
        "ORG-14", "STARTUP", "Usage-Based Developer Tool & Infrastructure Startup",
        "Replace brittle open-source glue with a 5-minute hosted engine and clean CLI/SDK.",
        "Core Systems Eng, OSS Maintainer, DX Writer, Technical AE",
        "Time-to-First-Hello-World < 3m; NRR > 130%",
        "Metered API/compute usage + SOC2 enterprise add-on", "Instant Sandbox + OpenTelemetry Telemetry",
    ),
    OrgArchetypeSpec(
        "ORG-15", "STARTUP", "Hyperlocal Quick-Commerce & B2B Marketplace",
        "Match supply and demand with tight SLA routing, inventory forecasting, and working-capital speed.",
        "Matching/Routing, Growth/Supply Ops, Pricing, Trust/Safety",
        "Contribution Margin 2 > 0; inventory turn > 20x",
        "Take rate + fulfillment SLA + ads/SaaS tools", "Dynamic SLA Dispatch + Automated Recon",
    ),
    OrgArchetypeSpec(
        "ORG-16", "STARTUP", "Autonomous Cybersecurity & Compliance Startup",
        "Continuously scan code, cloud posture, and vendor evidence to automate SOC2/ISO readiness.",
        "Security Research, Detection Eng, Integrations, GTM",
        "False-positive rate < 5%; audit prep time down 75%",
        "Annual recurring platform + asset-count tiers", "Continuous Policy-as-Code + Auto-Remediation PRs",
    ),
    OrgArchetypeSpec(
        "ORG-17", "STARTUP", "Productized Automation Agency -> SaaS Engine",
        "Generate day-1 reconciled cash via client deliverables and productize repeated DAG workflows.",
        "Solutions Architect, Automation Eng, Account Delivery",
        "Gross margin > 65%; 30%+ reusable template ratio",
        "Setup fee + monthly SLA retainer -> SaaS license", "n8n/Python Workflow Library + Client Portal",
    ),
    OrgArchetypeSpec(
        "ORG-18", "STARTUP", "DeepTech Hardware / Edge Telemetry & Grid Startup",
        "Pair low-cost sensors with edge inference and cloud digital twins for real-world resilience.",
        "Embedded/Firmware, Cloud Twin, Field Ops, Enterprise BD",
        "Fleet uptime > 99.5%; hardware payback < 12 months",
        "Hardware lease + recurring telemetry/alert SaaS", "OTA Firmware + Anomaly Edge Models",
    ),
)


CORE_COMPANY_ENGINES_12: tuple[CoreCompanyEngineSpec, ...] = (
    CoreCompanyEngineSpec("ENG-01", "L0_TRUST", "Identity, SSO & Zero-Trust Auth Engine", "Tenant RBAC, OIDC/SAML, MFA, API keys & scoped sessions", "99.999%", "Short-lived signed tokens + anomaly lock"),
    CoreCompanyEngineSpec("ENG-02", "L1_DATA", "Multi-Tenant Data & Storage Fabric", "Relational ACID DB, WAL backup, PITR & encrypted blobs", "99.99%", "Row-level tenant isolation + KMS envelope"),
    CoreCompanyEngineSpec("ENG-03", "L2_EVENTS", "Event Bus, Job Queue & Workflow DAG", "Async orchestration, retries, DLQ replay & cron cadences", "99.99%", "Idempotency keys + signed payload HMAC"),
    CoreCompanyEngineSpec("ENG-04", "L3_AI", "AI Model Gateway, RAG & Eval Engine", "Multi-LLM routing, token budgets, citation checks & red-team", "99.95%", "Prompt-injection firewall + PII redaction"),
    CoreCompanyEngineSpec("ENG-05", "L4_MONEY", "Billing, Metering & Double-Entry Clearing", "Usage metering, invoices, GST/FX & cash-vs-pipeline ledger", "99.999%", "Immutable hash-chained ledger + HITL payout"),
    CoreCompanyEngineSpec("ENG-06", "L5_DEV", "Developer API Mesh, SDK & MCP Bridge", "OpenAPI contracts, CLI, typed SDKs, webhooks & MCP tools", "99.99%", "Rate limits + strict schema validation"),
    CoreCompanyEngineSpec("ENG-07", "L6_EDGE", "Global Edge CDN, WAF & Compute Scheduler", "Geo-routing, caching, TLS, WASM sandboxes & spot failover", "99.995%", "DDoS mitigation + mTLS service mesh"),
    CoreCompanyEngineSpec("ENG-08", "L7_OPS", "Observability, Tracing & SLO Engine", "Structured logs, OTel traces, burn-rate alerts & dashboards", "99.99%", "PII scrubbing + tamper-evident audit sink"),
    CoreCompanyEngineSpec("ENG-09", "L8_SEC", "Security, SBOM & Supply-Chain Governance", "Dependency pinning, Merkle SBOM, secret scan & chaos tests", "99.99%", "Default-deny firewall + signed builds"),
    CoreCompanyEngineSpec("ENG-10", "L9_PROD", "Experimentation, Feature Flags & Analytics", "Gradual rollouts, A/B stats, funnels & cohort retention", "99.95%", "Kill-switch flags + consent isolation"),
    CoreCompanyEngineSpec("ENG-11", "L10_GTM", "Revenue Intelligence, CRM & Client Portal", "ICP scoring, proposal ROI, onboarding SLA & support desk", "99.9%", "HITL gate before external client blasts"),
    CoreCompanyEngineSpec("ENG-12", "L11_GOV", "Autonomous Agent OS & HITL Governor", "Multi-agent planning, memory vault & PendingActionsQueue", "99.99%", "SecurityGovernor hard stop on live actions"),
)


def list_full_tech_empire_universe() -> dict[str, Any]:
    """Return the complete V19B Tech Empire catalog and constitutional invariants."""
    era_counts: dict[str, int] = {"PAST": 0, "PRESENT": 0, "FUTURE": 0}
    for p in FLAGSHIP_PROJECTS_24:
        era_counts[p.era] = era_counts.get(p.era, 0) + 1

    org_counts: dict[str, int] = {"GCC": 0, "MNC": 0, "STARTUP": 0}
    for o in GCC_MNC_STARTUP_ARCHETYPES_18:
        org_counts[o.org_type] = org_counts.get(o.org_type, 0) + 1

    return {
        "flagship_projects_24": [asdict(p) for p in FLAGSHIP_PROJECTS_24],
        "org_archetypes_18": [asdict(o) for o in GCC_MNC_STARTUP_ARCHETYPES_18],
        "company_engines_12": [asdict(e) for e in CORE_COMPANY_ENGINES_12],
        "totals": {
            "flagship_projects_count": len(FLAGSHIP_PROJECTS_24),
            "era_counts": era_counts,
            "org_archetypes_count": len(GCC_MNC_STARTUP_ARCHETYPES_18),
            "org_type_counts": org_counts,
            "company_engines_count": len(CORE_COMPANY_ENGINES_12),
        },
        "invariants": {
            "settled_vs_pipeline_enforced": True,
            "security_governor_hitl_required": True,
            "simulation_only_no_live_provisioning": True,
        },
    }


__all__ = [
    "CORE_COMPANY_ENGINES_12",
    "FLAGSHIP_PROJECTS_24",
    "GCC_MNC_STARTUP_ARCHETYPES_18",
    "CoreCompanyEngineSpec",
    "FlagshipProjectSpec",
    "OrgArchetypeSpec",
    "list_full_tech_empire_universe",
]
