"""OMEGA Command Center: Unified Executive Cockpit, Natural-Language Q&A & Ecosystem State."""

from __future__ import annotations

from typing import Any

from omniverse.omega_atlas.agent_os import OmegaAgentOS, ToolRegistry
from omniverse.omega_atlas.financial_engine import (
    GlobalFinancialIntelligenceEngine,
    QuantResearchLab,
)
from omniverse.omega_atlas.knowledge_graph import (
    AcademicSourceRegistry,
    OmegaKnowledgeGraph,
    WorldResearchEngine,
)
from omniverse.omega_atlas.operations_workbench import (
    FDEWorkbench,
    OperationsWorkforceEngine,
)
from omniverse.omega_atlas.security import (
    OmegaSecurityPlane,
    Permission,
    Role,
    TenantContext,
)
from omniverse.omega_atlas.venture_talent_math import (
    CareerHubTruthService,
    CompanyIntelligenceService,
    MathSimulationLab,
    VentureStudioEngine,
)


class OmegaCommandCenter:
    """Central operating system uniting all 10 OMEGA ATLAS subsystems with RBAC & Q&A."""

    def __init__(self) -> None:
        self.security = OmegaSecurityPlane()
        self.tools = ToolRegistry()
        self.agent_os = OmegaAgentOS(security=self.security, tool_registry=self.tools)
        self.academic_registry = AcademicSourceRegistry()
        self.research = WorldResearchEngine(academic_registry=self.academic_registry, security=self.security)
        self.knowledge_graph = OmegaKnowledgeGraph()
        self.finance = GlobalFinancialIntelligenceEngine()
        self.quant_lab = QuantResearchLab(security=self.security)
        self.ops = OperationsWorkforceEngine(security=self.security)
        self.fde = FDEWorkbench()
        self.venture = VentureStudioEngine()
        self.companies = CompanyIntelligenceService()
        self.career_hub = CareerHubTruthService()
        self.math_lab = MathSimulationLab()

    def get_status_snapshot(self, ctx: TenantContext | None = None) -> dict[str, Any]:
        """Aggregate global ecosystem health, approvals, templates, agents & segregated metrics."""
        active_ctx = ctx or TenantContext(tenant_id="default", actor_id="system", role=Role.ANALYST)
        self.security.authorize(active_ctx, Permission.READ)
        pending = self.security.governor.get_pending_requests()
        fin_snap = self.finance.multi_asset_snapshot()
        return {
            "platform": "OMEGA ATLAS",
            "version": "1.0.0-ATLAS",
            "system_health": "OPERATIONAL",
            "tenant_id": active_ctx.tenant_id,
            "agents_count": len(self.agent_os.list_agents()),
            "registered_tools_count": len(self.tools.list_tools()),
            "academic_sources_count": len(self.academic_registry.list_sources(limit=200)),
            "companies_indexed_count": self.companies.total_indexed(),
            "ops_templates_count": len(self.ops.list_templates()),
            "venture_categories_count": len(self.venture.list_categories()),
            "pending_approvals_count": len(pending),
            "security_events_count": len(self.security.list_audit_events(active_ctx)),
            "fde_workspaces_count": len(self.fde.list_workspaces(active_ctx.tenant_id)),
            "market_snapshot": {
                "money_tbill_bey_pct": fin_snap["money_market"]["bond_equivalent_yield_pct"],
                "bond_10y_mod_dur": fin_snap["bond_market"]["modified_duration_years"],
                "crypto_basis_apr_pct": fin_snap["crypto_market"]["annualized_basis_pct"],
            },
        }

    def ask(self, *, ctx: TenantContext, question: str) -> dict[str, Any]:
        """Answer natural-language executive questions with evidence, recommendations & gated actions."""
        self.security.consume_rate_limit(ctx)
        self.security.authorize(ctx, Permission.READ)
        sanitized = self.security.sanitize_untrusted_text(question, source=f"cmd_center:{ctx.actor_id}")
        q_low = sanitized["clean_text"].lower()

        snap = self.get_status_snapshot(ctx)
        evidence: list[str] = [
            f"Agent OS active: {snap['agents_count']} specialized least-privilege agents via OmniRoute.",
            f"Pending human approvals in Security Governor: {snap['pending_approvals_count']}.",
        ]
        recs: list[str] = []

        if any(k in q_low for k in ("bond", "money", "market", "yield", "crypto", "finance")):
            fin = self.finance.multi_asset_snapshot()
            evidence.append(
                f"Bond 10Y Modified Duration={fin['bond_market']['modified_duration_years']}y, "
                f"DV01=${fin['bond_market']['dv01_per_million_usd']}/M; Money Market LCR={fin['money_market']['lcr_pct']}%."
            )
            recs.append("Run walk-forward Quant Lab stress tests before staging allocation proposals via Security Governor.")

        if any(k in q_low for k in ("company", "top", "competitor", "nvidia")):
            cos = self.companies.search_companies(query="AI", limit=3)
            evidence.append(f"Indexed {self.companies.total_indexed()} global companies (top match: {cos[0]['company_name']}).")
            recs.append("Review Venture Studio SOM vs SAM assumptions prior to entering new sectors.")

        if not recs:
            recs.append("Inspect FDE Workbench stages and Operations Workforce QA metrics in /atlas.")

        return {
            "question": sanitized["clean_text"],
            "injection_quarantined": sanitized["injection_detected"],
            "answer_summary": " ".join(evidence),
            "evidence": evidence,
            "recommended_actions": recs,
            "agents_count": snap["agents_count"],
            "pending_approvals_count": snap["pending_approvals_count"],
            "permitted_next_actions": ["GET /api/v1/atlas/command/status", "POST /api/v1/atlas/quant/backtest"],
        }
