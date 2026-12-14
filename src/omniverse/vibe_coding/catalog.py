"""First-Principles Vibe Coding Catalog: 12 Archetypes, 8 Engineering Laws & 16 Surgical Prompt Blueprints."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class VibeArchetype:
    """Reusable full-stack architectural template for AI-accelerated software delivery."""

    archetype_id: str
    slug: str
    name: str
    stack_key: str
    primary_languages: str
    core_capabilities: str
    security_guardrail: str
    default_pipeline_value_usd: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class VibeLaw:
    """Non-negotiable engineering invariant eliminating vibe-coding slop and security leaks."""

    law_id: str
    title: str
    rule_statement: str
    verification_mechanism: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class VibePromptBlueprint:
    """High-precision, ready-to-execute surgical prompt template for a core SDLC stage."""

    blueprint_id: str
    category: str
    title: str
    objective: str
    required_context_inputs: str
    prompt_template: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


VIBE_ARCHETYPES: tuple[VibeArchetype, ...] = (
    VibeArchetype("VB-01", "saas_control_plane", "Multi-Tenant AI SaaS Control Plane", "fullstack_fastapi_ts", "Python + TypeScript + SQLite/Postgres", "Tenant-isolated FastAPI router, Pydantic schemas, Stripe/Razorpay settlement separation & React/HTML dashboard", "TrustedHostMiddleware, CSP headers, parameterized SQL, HITL payout gate", 6000.0),
    VibeArchetype("VB-02", "polyglot_zero_latency_kernel", "Zero-Latency Systems & Native Kernel", "polyglot_rust_go_cpp", "Rust + Go + C++23 + Python PyO3", "SIMD/lock-free computation engine wrapped in safe FFI and HTTP/gRPC endpoints", "Memory-safe bounds checks, differential cross-language parity tests", 8500.0),
    VibeArchetype("VB-03", "mcp_agent_orchestrator", "Agentic Workflow & MCP Tool Fabric", "mcp_agent_swarm", "Python + JSON-RPC 2.0 Stdio + Async", "Least-privilege multi-agent router, deterministic tool schemas, resources & checkpoints", "Path traversal block, tool RBAC enforcement, offline replay bundle", 7200.0),
    VibeArchetype("VB-04", "fintech_clearinghouse_ledger", "Institutional Fintech & Double-Entry Clearinghouse", "fintech_clearing", "Python + SQLite WAL + Go", "Double-entry ledger conservation, invoice state machine, UPI/FX tax & LUT calculator", "Strict Pipeline Value vs Reconciled Collected Revenue split + HITL transfer gate", 9500.0),
    VibeArchetype("VB-05", "llm_inference_cost_router", "Multi-Model LLM Gateway & Token Router", "ai_gateway_router", "Python + TypeScript + Redis/SQLite", "Adaptive SLM-to-Frontier routing, prompt caching, fallback breakers & unit-economics telemetry", "Prompt-injection sanitization, secret redaction, hard per-tenant budget ceiling", 5800.0),
    VibeArchetype("VB-06", "deeptech_university_venture", "University Research-to-B2B Venture Engine", "university_deeptech", "Python + NumPy + FastAPI + SQLite", "Productized cryptographic, FlashAttention, Black-Litterman & BFT optimization APIs", "Exact numerical convergence tests + outbound GTM gated by SecurityGovernor", 9000.0),
    VibeArchetype("VB-07", "glassmorphic_war_room_ui", "Interactive War Room & Telemetry Frontend", "interactive_web_ui", "TypeScript + HTML5/CSS3 + Vite/React", "Zero-bloat responsive dark telemetry console with live fetch/WebSocket controls", "Strict HTML escaping against XSS + zero unescaped inline script injection", 4500.0),
    VibeArchetype("VB-08", "appsec_owasp_llm_shield", "AppSec & OWASP LLM Top-10 Shield", "appsec_shield", "Python AST + Regex + HMAC-SHA256", "AST static verifier blocking eval/shell=True/f-string SQL/secrets & indirect injection", "Fail-closed AST firewall + tamper-evident SHA-256 chain logging", 7500.0),
    VibeArchetype("VB-09", "distributed_pbft_resilience_fabric", "Distributed PBFT Consensus & Crash-Recovery Mesh", "distributed_fabric", "Go + Rust + Python + SQLite", "Byzantine 3f+1 quorum verification, durable WAL step checkpoints, HTTP 500 breaker & DLQ replay", "Zero duplicated side-effects under mid-run worker crashes", 8800.0),
    VibeArchetype("VB-10", "cross_border_agency_roi_forge", "Global B2B ROI, FX Pricing & GST-LUT Engine", "global_b2b_agency", "Python + FastAPI + Markdown/HTML", "FX conversion, 0%-GST LUT margin math, client payback days & macro DSO shock stress-testing", "Client outreach & proposal dispatch blocked pending HITL sign-off", 5500.0),
    VibeArchetype("VB-11", "self_healing_tdd_ci_factory", "Self-Healing Red-Green-Refactor CI Factory", "tdd_ci_factory", "Python + Pytest + Ruff + Cargo + tsc", "Automated ADR -> Red test -> minimal green patch -> Ruff/Go/Cargo/tsc verification loop", "Zero skipped assertions and zero unverified completion claims", 5000.0),
    VibeArchetype("VB-12", "sovereign_super_prompt_compiler", "Grounded Multi-Layer Super-Prompt Compiler", "prompt_compiler", "Python + Markdown + ElementTree XML", "Repository-grounded MD + validated XML compiler fusing live system state, code & SLAs", "No fabricated paths/symbols; XML validated with ET.fromstring and SHA-256 hashed", 6500.0),
)

VIBE_LAWS: tuple[VibeLaw, ...] = (
    VibeLaw("VC-LAW-01", "Locate & Read Before Editing", "Never modify symbols, paths, or schemas from memory; grep/inspect exact interfaces first.", "Static reference verification + diff inspection"),
    VibeLaw("VC-LAW-02", "Red-Green-Refactor Discipline", "Write failing pytest specs proving the contract before implementing production code; never relax failing assertions.", "Observed Red output followed by 100% Green pytest run"),
    VibeLaw("VC-LAW-03", "Fail Closed on Vibe Security Bugs", "Ban eval(), exec(), subprocess(..., shell=True), bare except: pass, hardcoded keys, and string-interpolated SQL.", "AST VibeCodeAuditor score == 100 and zero critical violations"),
    VibeLaw("VC-LAW-04", "Settled Cash vs Pipeline Value Separation", "Keep Reconciled Collected Revenue (actual settled money) strictly isolated from Pipeline Value or paper valuations.", "Accounting invariant asserts settled cash == 0.0 on pre-settlement quotes"),
    VibeLaw("VC-LAW-05", "SecurityGovernor HITL Gate on Gated Operations", "Pause external emails/blasts, live financial transfers, production deployments, and broker orders behind PendingActionsQueue.", "SecurityGovernor check returning GATED_PENDING_APPROVAL by default"),
    VibeLaw("VC-LAW-06", "Zero Hallucinated Metrics or Fake Fallbacks", "Every metric, file path, test count, and API status reported must come from actual tool execution after the final edit.", "Final answer accuracy gate & artifact manifest hashing"),
    VibeLaw("VC-LAW-07", "Small Single-Purpose Deep Modules", "Avoid monolithic spaghetti files and duplicated logic; isolate domain catalog, core engine, prompt compiler, routes, and tests.", "Module cohesion + Ruff complexity/lint clean pass"),
    VibeLaw("VC-LAW-08", "Multi-Toolchain Verification Before Completion", "Run ruff check, pytest, go test/vet, cargo check, tsc --noEmit, and ship readiness scripts before declaring done.", "Zero exit codes across every applicable repo toolchain"),
)

VIBE_PROMPT_BLUEPRINTS: tuple[VibePromptBlueprint, ...] = (
    VibePromptBlueprint("VP-01", "Architecture & Build", "Greenfield Vertical-Slice Product Builder", "Turn a natural-language product idea into a tested multi-tenant vertical slice", "Target intent, tech stack, database schema, security boundary", "Design ADR -> write failing Red tests -> implement minimal catalog/engine/API/UI slice -> prove zero lint/test errors."),
    VibePromptBlueprint("VP-02", "Debugging", "Root-Cause First-Principles Debugger", "Diagnose flaky bugs or regressions without guessing symptoms", "Failing test output, stack trace, minimal reproducer", "Reproduce deterministically -> isolate exact state transition -> fix root cause (never catch-and-ignore) -> add regression test."),
    VibePromptBlueprint("VP-03", "AppSec", "AST & OWASP Top-10 Vulnerability Eliminator", "Audit AI-generated code for injection, traversal, SSRF, and secret leakage", "Source diff, routes, SQL queries, file paths", "Trace untrusted inputs -> replace string SQL with bindings -> block '..' traversal -> enforce SecurityGovernor HITL gates."),
    VibePromptBlueprint("VP-04", "Performance", "Hot-Path Latency & Memory Profiler", "Eliminate O(N^2) bottlenecks, redundant IO, and N+1 SQL queries", "Measured baseline timings, target latency p95 SLA", "Measure before optimizing -> batch IO / add index / move numeric kernel to vector or Rust/Go -> benchmark exact speedup."),
    VibePromptBlueprint("VP-05", "Frontend UI", "Glassmorphic Interactive War Room Craft", "Build crisp, fast UI panels wired to real backend API endpoints", "API JSON schema, target user workflows, dark palette rules", "Escape dynamic strings (XSS-safe), avoid dummy mock data, connect live fetch actions, keep typography legible & responsive."),
    VibePromptBlueprint("VP-06", "Data & SQL", "Transactional Double-Entry & Safe Migration", "Design SQLite/Postgres tables with WAL durability and conservation laws", "Entity relations, idempotency key, cash vs pipeline rules", "Enforce NOT NULL/CHECK/foreign keys, parameterize every query, isolate Pipeline Value from Reconciled Collected Revenue."),
    VibePromptBlueprint("VP-07", "Refactoring", "Deep-Module Anti-Duplication Cleanup", "Shrink fragile god-functions into clean tested domain modules", "Existing symbol call sites and caller tests", "Identify shared invariants -> extract cohesive helpers -> preserve public API signatures -> run full suite to confirm zero regression."),
    VibePromptBlueprint("VP-08", "MCP & Agents", "JSON-RPC 2.0 MCP Server & Resource Synthesizer", "Expose internal engines safely to coding agents via MCP tools, resources, prompts", "Engine methods, JSON schema params, least-privilege roles", "Define narrow tool contracts, validate arguments strictly, expose read-only omniverse:// resources & test stdio roundtrip."),
    VibePromptBlueprint("VP-09", "API Contracts", "FastAPI OpenAPI-First Endpoint Forge", "Add typed Pydantic request/response routes with clean error status codes", "Domain actions, auth middleware, CSP/CORS constraints", "Validate Pydantic models, return structured 4xx on bad input, exclude internals on prod, verify TestClient & openapi.json."),
    VibePromptBlueprint("VP-10", "Chaos & SRE", "Crash-Recovery, Circuit-Breaker & DLQ Proof", "Prove workflows survive mid-run crashes and downstream 500 storms", "Step checkpoint store, retry budget, idempotency key", "Simulate crash mid-step -> resume without re-executing completed side-effects -> trip breaker on 5x 500 -> replay DLQ safely."),
    VibePromptBlueprint("VP-11", "Economics", "Unit Economics, FX/GST-LUT & Payback Modeler", "Quantify client ROI, gross margin, DSO sensitivity, and break-even", "COGS, hourly value, FX rate, billing frequency", "Separate upfront quotes (Pipeline) from bank-settled revenue; model pessimistic shock case before pitching."),
    VibePromptBlueprint("VP-12", "Swarm", "Parallel Multi-Agent Divide-and-Conquer Coordinator", "Split independent modules across specialist subagents with clean contracts", "Disjoint file ownership map, interface schemas, merge gate", "Assign non-overlapping file scopes to subagents -> integrate -> run full-repo Ruff + pytest + typecheck cleanly."),
    VibePromptBlueprint("VP-13", "Ship Gate", "Production Container & Readiness Verification", "Verify OpenAPI export, security scans, evals, and deployment checklists", "Target cloud platform, env secrets list, readiness script", "Ensure zero hardcoded secrets, non-root containers, passing healthz/readyz, and verified antigravity orchestrator script."),
    VibePromptBlueprint("VP-14", "CLI & DX", "Composable JSON-First CLI & Skill Packager", "Create ergonomic subcommands with deterministic --verify exit codes", "Subparser args, JSON schema, SKILL.md metadata", "Support --build-everything, --verify, and JSON output; pair with valid YAML-frontmatter SKILL.md + runnable script."),
    VibePromptBlueprint("VP-15", "Math & AI", "Research Equation-to-Verified-Kernel Translator", "Translate algorithmic papers (FlashAttention, RSA, Black-Litterman) to tested code", "Exact equations, numerical tolerances, reference oracle", "Test against naive exact baseline within 1e-9 / 1e-6 tolerance before optimizing or packaging for enterprise API use."),
    VibePromptBlueprint("VP-16", "Slop Firewall", "Pre-Commit Vibe Code AST & Style Gatekeeper", "Reject fragile LLM outputs before they reach main branch", "Raw generated source code or diff patch", "Run Python AST audit (ban eval/shell=True/raw SQL/bare pass/secrets) + Ruff + Pytest prior to human sign-off."),
)


def list_vibe_archetypes() -> tuple[VibeArchetype, ...]:
    """Return all 12 first-principles Vibe Coding architectural archetypes."""
    return VIBE_ARCHETYPES


def list_vibe_laws() -> tuple[VibeLaw, ...]:
    """Return all 8 non-negotiable Vibe Coding quality & security laws."""
    return VIBE_LAWS


def list_vibe_prompt_blueprints() -> tuple[VibePromptBlueprint, ...]:
    """Return all 16 reusable surgical Vibe Coding prompt templates."""
    return VIBE_PROMPT_BLUEPRINTS
