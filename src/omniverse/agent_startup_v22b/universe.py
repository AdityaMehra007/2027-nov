"""Canonical Universe for V22B: Agent-First Startup & Gemini Autonomous Workforce OS (ADR-0027)."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class StartupDepartmentSpec:
    dept_id: str
    name: str
    mandate: str
    primary_kpi: str
    cadence: str
    hitl_required_for: str


@dataclass(frozen=True)
class GeminiWorkforceRoleSpec:
    role_id: str
    title: str
    dept_id: str
    model_tier: str
    permission_tier: str
    mcp_tools: tuple[str, ...]
    daily_token_budget: int
    escalation_trigger: str


@dataclass(frozen=True)
class DeploymentPlaybookSpec:
    playbook_id: str
    phase: str
    title: str
    transport_or_layer: str
    verification_gate: str
    failure_recovery: str


STARTUP_DEPARTMENTS_10: tuple[StartupDepartmentSpec, ...] = (
    StartupDepartmentSpec("DEPT-01", "Executive Strategy & Capital", "Prioritize highest-ROI beachheads and weekly kill-switch reviews", "Weekly Ship Velocity & Runway Months", "DAILY/WEEKLY", "Budget reallocation or pivot"),
    StartupDepartmentSpec("DEPT-02", "Product & Spec Architecture", "Convert validated customer pain into ADRs and tracer-bullet specs", "Spec-to-Merge Cycle Time", "DAILY", "Breaking public API changes"),
    StartupDepartmentSpec("DEPT-03", "Autonomous Engineering", "Implement modular code with TDD red-green-refactor cycles", "100% Test Pass Rate & Zero Lint", "CONTINUOUS", "Production schema migrations"),
    StartupDepartmentSpec("DEPT-04", "QA, Eval & Red-Team", "Run deterministic golden evals, Browser QA, and OWASP LLM checks", "Eval Pass Rate & p95 Latency", "PRE_RELEASE", "Waiving any safety gate"),
    StartupDepartmentSpec("DEPT-05", "Security & Governance", "Enforce RBAC, tenant isolation, secret redaction, and HITL queues", "0 Leaked Secrets / 0 Cross-Tenant Reads", "CONTINUOUS", "Any policy override"),
    StartupDepartmentSpec("DEPT-06", "Growth, SEO & Authority", "Produce grounded technical content, teardowns, and programmatic pages", "Qualified Inbound Leads", "WEEKLY", "Public brand launches or ad spend"),
    StartupDepartmentSpec("DEPT-07", "Enterprise Sales & ABM", "Research ICP prospects and draft proof-first value proposals", "Pipeline Value (strictly isolated)", "DAILY", "Sending external client outreach blasts"),
    StartupDepartmentSpec("DEPT-08", "Customer Onboarding & Ops", "Provision sandbox demos, runbooks, and SLA monitoring", "Time-to-First-Value & SLA %", "CONTINUOUS", "Contractual SLA credits"),
    StartupDepartmentSpec("DEPT-09", "Treasury & Unit Economics", "Reconcile settled cash vs pipeline and track gross margin", "Reconciled Collected Revenue & Net Margin", "DAILY", "Any live payout or bank transfer"),
    StartupDepartmentSpec("DEPT-10", "Legal, Tax & Compliance", "Prepare GST-LUT/44ADA checklists, DPAs, and audit trails", "Audit Chain Integrity & Filing Readiness", "MONTHLY", "Signing contracts or regulatory filings"),
)

GEMINI_WORKFORCE_ROLES_12: tuple[GeminiWorkforceRoleSpec, ...] = (
    GeminiWorkforceRoleSpec("WFR-01", "Chief Planner Orchestrator", "DEPT-01", "PLANNER", "ANALYZE", ("atlas_command_status", "omega_goals_weekly_review"), 180_000, "Conflicting strategic priorities"),
    GeminiWorkforceRoleSpec("WFR-02", "Product Spec Architect", "DEPT-02", "PLANNER", "WRITE_WORKSPACE", ("knowledge_search", "omega_hybrid_rag"), 140_000, "Unclear user requirement"),
    GeminiWorkforceRoleSpec("WFR-03", "Staff Implementation Engineer", "DEPT-03", "EXECUTOR", "EXECUTE_SANDBOX", ("vibe_coding_compile_and_audit", "polyglot_inventory"), 260_000, "Repeated test failure > 2x"),
    GeminiWorkforceRoleSpec("WFR-04", "MCP & Integration Engineer", "DEPT-03", "EXECUTOR", "EXECUTE_SANDBOX", ("omni_stack_inventory", "build_everything_status"), 180_000, "Breaking MCP schema"),
    GeminiWorkforceRoleSpec("WFR-05", "Eval & Red-Team Verifier", "DEPT-04", "VERIFIER", "EXECUTE_SANDBOX", ("omega_eval_redteam", "qa_workflow_search"), 150_000, "Any eval or OWASP failure"),
    GeminiWorkforceRoleSpec("WFR-06", "Browser & UI QA Agent", "DEPT-04", "EXECUTOR", "READ", ("get_system_status", "nexus_overview"), 120_000, "HTTP >= 400 or console error"),
    GeminiWorkforceRoleSpec("WFR-07", "AppSec Sentinel", "DEPT-05", "VERIFIER", "APPROVE_GATED", ("it_guardian_run_missions", "omega_verified_sql"), 140_000, "Injection or secret finding"),
    GeminiWorkforceRoleSpec("WFR-08", "Growth & Content Strategist", "DEPT-06", "EXECUTOR", "WRITE_WORKSPACE", ("generate_growth_kit", "market_influence_overview"), 120_000, "External publishing gate"),
    GeminiWorkforceRoleSpec("WFR-09", "ABM Proposal Architect", "DEPT-07", "PLANNER", "WRITE_WORKSPACE", ("market_influence_roi_proposal", "bba_company_battle_brief"), 130_000, "External blast requires HITL"),
    GeminiWorkforceRoleSpec("WFR-10", "Autonomous Ops Dispatcher", "DEPT-08", "EXECUTOR", "MANAGE_WORKFLOW", ("omega_dispatch_run", "perpetual_ops_run_tick"), 160_000, "Circuit breaker OPEN / DLQ > 0"),
    GeminiWorkforceRoleSpec("WFR-11", "Treasury Reconciliation Analyst", "DEPT-09", "VERIFIER", "ANALYZE", ("daily_treasury_overview", "money_engine_unit_economics"), 110_000, "Settled vs pipeline mismatch"),
    GeminiWorkforceRoleSpec("WFR-12", "Compliance & Risk Officer", "DEPT-10", "VERIFIER", "APPROVE_GATED", ("trillion_conglomerate_overview", "investments_overview"), 110_000, "Legal/tax/fiduciary flag"),
)

DEPLOYMENT_PLAYBOOKS_8: tuple[DeploymentPlaybookSpec, ...] = (
    DeploymentPlaybookSpec("DEP-01", "BOOTSTRAP", "Local stdio MCP Workforce", "Antigravity mcp_config.json (stdio)", "Pure stdout JSON-RPC round-trip", "Stderr log triage + server refresh"),
    DeploymentPlaybookSpec("DEP-02", "API_MESH", "Remote Streamable HTTP MCP", "HTTPS POST /mcp + OAuth/Bearer", "200 JSON-RPC / 202 notifications", "Stateless container restart"),
    DeploymentPlaybookSpec("DEP-03", "MODEL_ROUTING", "Gemini Planner-Executor Tiering", "OmniRoute / Orchestrator budget", "Gross margin & token cap check", "Fallback to faster executor tier"),
    DeploymentPlaybookSpec("DEP-04", "DURABILITY", "Crash-Resumable Agent Kernel", "SQLite/Postgres WAL checkpoints", "reexecuted_steps == 0 proof", "Resume from last committed step"),
    DeploymentPlaybookSpec("DEP-05", "RESILIENCE", "Circuit Breaker & DLQ Auto-Replay", "Async retry + idempotency keys", "5x 500 opens breaker; DLQ == 0", "Idempotent replay after health OK"),
    DeploymentPlaybookSpec("DEP-06", "QUALITY", "Deterministic Eval & Red-Team Gate", "100-case eval + Browser QA", "GREEN_READY ship gate", "Block release until regression fixed"),
    DeploymentPlaybookSpec("DEP-07", "SECURITY", "HITL Approval Firewall", "SecurityGovernor + PendingActionsQueue", "0 unauthorized live side effects", "Quarantine action pending human sign-off"),
    DeploymentPlaybookSpec("DEP-08", "FINOPS", "Settled-Cash Treasury Loop", "Double-entry cash vs pipeline DB", "Hash chain intact & balanced", "Halt discretionary token spend on overrun"),
)


def list_agent_first_startup_universe() -> dict[str, Any]:
    """Return canonical V22B Agent-First Startup & Gemini Workforce universe."""
    total_daily_tokens = sum(r.daily_token_budget for r in GEMINI_WORKFORCE_ROLES_12)
    tier_counts: dict[str, int] = {}
    for r in GEMINI_WORKFORCE_ROLES_12:
        tier_counts[r.model_tier] = tier_counts.get(r.model_tier, 0) + 1
    return {
        "departments_10": [asdict(d) for d in STARTUP_DEPARTMENTS_10],
        "gemini_workforce_roles_12": [asdict(r) for r in GEMINI_WORKFORCE_ROLES_12],
        "deployment_playbooks_8": [asdict(p) for p in DEPLOYMENT_PLAYBOOKS_8],
        "totals": {
            "departments_count": len(STARTUP_DEPARTMENTS_10),
            "roles_count": len(GEMINI_WORKFORCE_ROLES_12),
            "playbooks_count": len(DEPLOYMENT_PLAYBOOKS_8),
            "model_tier_counts": tier_counts,
            "total_daily_token_budget": total_daily_tokens,
        },
        "invariants": {
            "settled_vs_pipeline_enforced": True,
            "security_governor_hitl_required": True,
            "live_external_actions_allowed": False,
            "guaranteed_returns_offered": False,
        },
    }
