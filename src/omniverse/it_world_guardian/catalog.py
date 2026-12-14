"""Complete IT Industry Catalog: 20 Principal Professional Tracks & 10 World-Improvement Missions."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class ITIndustryTrack:
    """Principal IT specialization mapping systems engineering, security & real industry projects."""

    track_id: str
    slug: str
    role_title: str
    domain_pillar: str
    core_stack: str
    signature_project: str
    defensive_invariant: str
    target_enterprise_quote_usd: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class WorldImprovementMission:
    """Concrete engineering mission applying systems & security capability for positive global impact."""

    mission_id: str
    slug: str
    mission_name: str
    humanitarian_focus: str
    system_integration: str
    verifiable_metric: str
    ethical_guardrail: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


IT_INDUSTRY_TRACKS_20: tuple[ITIndustryTrack, ...] = (
    ITIndustryTrack("IT-01", "principal_appsec_architect", "Principal Application Security & AppSec Architect", "Defensive Security", "Python AST + VerifiedSQL + FastAPI CSP", "Zero-Injection AST Vibe & SQL Firewall", "Zero unparameterized SQL, zero eval/shell=True", 8500.0),
    ITIndustryTrack("IT-02", "authorized_threat_defender", "Authorized Red/Blue Team & Threat Modeling Lead", "Defensive Security", "Threat Trees + HMAC-SHA256 + SecOps", "Replay-Proof Zero-Trust Defense Simulator", "AUTHORIZED_DEFENSIVE_AND_CIVIC_ONLY", 9000.0),
    ITIndustryTrack("IT-03", "kernel_ebpf_systems", "Kernel, Compiler & eBPF Systems Engineer", "Systems & Compilers", "Rust + C++23 + LLVM Bytecode + eBPF", "Zero-Allocation Real-Time Telemetry Kernel", "Memory safety & deterministic bounded latency", 9200.0),
    ITIndustryTrack("IT-04", "staff_distributed_systems", "Staff Distributed Systems & Consensus Architect", "Distributed Systems", "Go + Rust + PBFT + Consistent Hashing", "Byzantine Quorum 3f+1 Partition Mesh", "Liveness and safety across f Byzantine faults", 9500.0),
    ITIndustryTrack("IT-05", "kubernetes_platform_eng", "Kubernetes, Multi-Cloud & Platform Principal", "Cloud & Platform", "Docker + K8s + Terraform + Python", "Non-Root Zero-Trust GitOps Control Plane", "Least-privilege RBAC & zero leaked image secrets", 8000.0),
    ITIndustryTrack("IT-06", "sre_chaos_resilience", "Site Reliability & Chaos Engineering Director", "Reliability & SRE", "SQLite WAL + Circuit Breakers + DLQ", "Mid-Crash Idempotent Checkpointing Fabric", "0 re-executed side-effects across crash recovery", 8800.0),
    ITIndustryTrack("IT-07", "ai_ml_inference_platform", "Staff AI/ML Platform & Inference Architect", "AI Systems", "PyTorch/NumPy + FlashAttention + OmniRoute", "Exact Tiled Attention & Token Cost Router", "Numerical equivalence < 1e-9 + cost budgets", 9600.0),
    ITIndustryTrack("IT-08", "database_storage_internals", "Database Internals & Storage Engine Architect", "Data Storage", "Python + SQLite WAL + FTS5 + LSM Tree", "MemTable/SSTable Compaction & FTS5 Index", "Acid durability & strict Pipeline vs Cash ledger", 8600.0),
    ITIndustryTrack("IT-09", "fintech_clearing_architect", "Fintech Double-Entry & DPI Settlement Architect", "Financial Engineering", "Python + Go + UPI/RTGS + GST-LUT", "Conservation-Law Multi-Currency Clearing Engine", "sum(debits) == sum(credits) & settled cash isolation", 9800.0),
    ITIndustryTrack("IT-10", "zerotrust_network_quic", "Networking, QUIC/TLS & Edge Gateway Lead", "Networking & Edge", "Go + HTTP/3 + TrustedHost + Rate Limiter", "Edge DDoS Guard & Replay-Safe Webhook Bus", "HMAC replay timestamp bounds & host allowlists", 8200.0),
    ITIndustryTrack("IT-11", "cryptography_pq_engineer", "Cryptography & Post-Quantum Attestation Lead", "Applied Crypto", "RSA + SHA-256 Merkle DAG + Lattice/KDF", "Merkle SBOM Provenance & Immutable Audit Log", "1-byte tamper detected deterministically", 9400.0),
    ITIndustryTrack("IT-12", "devsecops_supply_chain", "DevSecOps, SBOM & Supply-Chain Integrity Lead", "DevSecOps", "Ruff + Cargo + Go Vet + Checksum Manifests", "Hermetic Build-Everything Chain Verifier", "Terminal chain SHA-256 over all artifact builds", 8400.0),
    ITIndustryTrack("IT-13", "frontend_design_systems", "Frontend Performance & Design Systems Principal", "UI & Product", "TypeScript + React/Vite + HTML5/CSS3", "Zero-Bloat Interactive War Room Cockpit", "Strict HTML escaping against DOM/XSS", 7500.0),
    ITIndustryTrack("IT-14", "realtime_data_lakehouse", "Real-Time Streaming & Lakehouse Principal", "Data Engineering", "DuckDB + SQLite + Parquet + Polars", "Multi-Source Analytics & Anomaly Telemetry", "Zero schema drift & read-only SQL sandboxing", 8300.0),
    ITIndustryTrack("IT-15", "iam_vault_identity_lead", "Identity, IAM & Least-Privilege Vault Architect", "Identity & Access", "AgentOS 25-Role RBAC + SecurityGovernor", "Scoped Token Broker & HITL Approval Queue", "PendingActionsQueue blocks unapproved transfers", 8100.0),
    ITIndustryTrack("IT-16", "mcp_agent_protocol_eng", "Autonomous Agents & MCP Protocol Architect", "Agentic Systems", "JSON-RPC 2.0 Stdio MCP + FastMCP Bridge", "66-Tool Standardized Agent Control Protocol", "Strict JSON schema validation & resource isolation", 8900.0),
    ITIndustryTrack("IT-17", "hardware_rtos_qec_eng", "Hardware, SystemVerilog RTL & Quantum QEC Eng", "Hardware & Quantum", "C++23 RTOS + SystemVerilog + OpenQASM 3.0", "Tokamak Interlock + Surface-Code Decoder", "Zero dynamic alloc in RTOS + unitary checks", 9300.0),
    ITIndustryTrack("IT-18", "cloud_finops_economics", "FinOps, Unit Economics & ROI Engineering Director", "FinOps & Strategy", "Python + ROIC/WACC + FX/DSO Stress", "CFO Payback & Gross-Margin Optimizer", "Conservative downside shock survival >= 1.5x ROI", 7900.0),
    ITIndustryTrack("IT-19", "formal_qa_mutation_lead", "QA, Formal Verification & Mutation Testing Lead", "Quality Engineering", "Pytest + Red-Green TDD + 100-Case Eval", "OWASP LLM Top-10 & Regression Test Suite", "100% deterministic pass without skipped checks", 7600.0),
    ITIndustryTrack("IT-20", "planetary_civic_cto", "Civic-Tech, Climate & Global Infrastructure CTO", "World Impact CTO", "AetherRiskEngine + Academy-100 + Omniverse", "Global Hazard Early-Warning & Public Good Grid", "Equitable open access & strict HITL safety rails", 9900.0),
)

WORLD_MISSIONS_10: tuple[WorldImprovementMission, ...] = (
    WorldImprovementMission("WM-01", "climate_flood_early_warning", "Planetary Flood, Seismic & Heat Early-Warning Mesh", "Disaster Preparedness & Life Safety", "AetherRiskEngine WGS84 multi-city telemetry", "Real-time Hazard Index evaluated for Bengaluru, Tokyo, Mumbai & Phoenix", "Alerts verified before mass broadcast via SecurityGovernor"),
    WorldImprovementMission("WM-02", "hospital_clean_microgrid", "Hospital & Rural Clinic Clean-Power Microgrid Optimizer", "Healthcare Energy Continuity", "MIT Economic Dispatch Kernel + Battery Reserve", "Minimized generation USD keeping clean/emergency reserve online", "Zero unverified automated grid switching without operator check"),
    WorldImprovementMission("WM-03", "public_dpi_zero_leak_clearing", "Population-Scale Welfare & DPI Settlement Conservation", "Financial Inclusion", "IISc / IIT Bombay Double-Entry Settlement", "sum(debits) == sum(credits) with 0 leakage", "Reconciled Collected Revenue strictly separated from quotes"),
    WorldImprovementMission("WM-04", "open_source_supply_chain_shield", "Open-Source Ecosystem AST Injection & Secret Shield", "Cyber Resilience for Public Software", "V10B AST Vibe Auditor + VerifiedSQL Firewall", "100% rejection of shell=True, eval(), and raw SQL strings", "AUTHORIZED_DEFENSIVE_AND_CIVIC_ONLY"),
    WorldImprovementMission("WM-05", "merkle_public_procurement_audit", "Immutable Public Infrastructure & Tender Audit Trail", "Anti-Corruption & Transparency", "SHA-256 Merkle Tree + HMAC-SHA256 Attestation", "1-byte record modification triggers immediate tamper detection", "Zero silent log overwrites"),
    WorldImprovementMission("WM-06", "universal_cs_university_bridge", "Free Global CS, Hacker & Top-100 University Skill Bridge", "Accessible STEM Education", "DevUniverse 44,976 FTS5 + Academy-100 B2B", "Verified STEM & IT career pathways indexed globally", "Truthful skill/prerequisite verification"),
    WorldImprovementMission("WM-07", "healthcare_privacy_telemetry", "Hospital & Citizen PII Secret-Redaction Firewall", "Medical Data Privacy", "AppSec Redactor + Least-Privilege AgentOS", "Zero secret/credential leakage across tenant boundaries", "Strict tenant isolation enforced in OmegaSecurityPlane"),
    WorldImprovementMission("WM-08", "crisis_coordination_pbft_mesh", "Byzantine Fault-Tolerant Civic Emergency Mesh", "Humanitarian Coordination", "ETH Zurich 3f+1 PBFT Consensus Kernel", "Network consensus holds under f faulty nodes", "Deterministic quorum receipt logging"),
    WorldImprovementMission("WM-09", "green_compute_inference_router", "Low-Carbon AI Inference & FlashAttention Router", "Sustainable AI Infrastructure", "Stanford Tiled FlashAttention + AI Foundry", "Exact numerical match < 1e-9 while cutting redundant memory IO", "Budget & margin floors enforced"),
    WorldImprovementMission("WM-10", "reproducible_science_archive", "Tamper-Proof Open Science & Engineering Archive", "Open Scientific Integrity", "BuildEverything SHA-256 Chain + Replay Bundles", "Reproducible 23-stage cryptographic chain verification", "Zero fabricated or extrapolated experimental results"),
)


def list_it_industry_tracks() -> tuple[ITIndustryTrack, ...]:
    """Return all 20 Principal IT Industry specializations & flagship systems."""
    return IT_INDUSTRY_TRACKS_20


def list_world_improvement_missions() -> tuple[WorldImprovementMission, ...]:
    """Return all 10 executable civic-tech & global improvement engineering missions."""
    return WORLD_MISSIONS_10
