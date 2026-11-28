"""FastAPI routes & dark-mode Command Console for OMEGA ATLAS."""

from __future__ import annotations

import datetime as dt
from dataclasses import asdict
from typing import Any, Callable, Dict, List, Optional

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from omniverse.omega_atlas.apex_billion_prompt import (
    compile_apex_billion_prompt,
    make_everything_apex,
)
from omniverse.omega_atlas.automation_suite import (
    AUTOMATION_BLUEPRINTS_60,
    SovereignAutomationEngine,
)
from omniverse.omega_atlas.bangalore_sovereign import (
    BangaloreSovereignEngine,
    compile_bangalore_sovereign_prompt,
)
from omniverse.omega_atlas.brandops_engine import BrandOpsEngine
from omniverse.omega_atlas.command_center import OmegaCommandCenter
from omniverse.omega_atlas.daily_life_300 import DAILY_LIFE_300_CATALOG, DailyLifePlaybookEngine
from omniverse.omega_atlas.durable_kernel import (
    DurableAgentKernel,
    KernelBudgetExceededError,
)
from omniverse.omega_atlas.eval_redteam_suite import EvalRedTeamSuite
from omniverse.omega_atlas.financial_engine import LookAheadBiasError
from omniverse.omega_atlas.goals_engine import OmegaGoalsEngine
from omniverse.omega_atlas.hybrid_rag import HybridRAGEngine
from omniverse.omega_atlas.knowledge_graph import EntityType
from omniverse.omega_atlas.security import (
    AtlasPermissionError,
    AtlasRateLimitError,
    Permission,
    Role,
    TenantContext,
)
from omniverse.omega_atlas.universe_fabric import UniverseHyperFabric
from omniverse.omega_atlas.verified_sql import SQLSecurityError, VerifiedSQLEngine


# ---------------------------------------------------------------------------
# Request Schemas (Strict Pydantic Validation)
# ---------------------------------------------------------------------------

class AskRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=2000)
    tenant_id: str = "default"
    role: str = "ANALYST"


class AgentExecuteRequest(BaseModel):
    role_name: str
    prompt: str = Field(..., min_length=1, max_length=4000)
    requested_tool: Optional[str] = None
    tool_payload: Dict[str, Any] = Field(default_factory=dict)
    tenant_id: str = "default"
    actor_id: str = "api_actor"
    role: str = "ANALYST"


class ResearchSynthesizeRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=500)
    documents: List[Dict[str, Any]] = Field(default_factory=list)
    tenant_id: str = "default"
    role: str = "ANALYST"


class KnowledgeNodeRequest(BaseModel):
    node_id: str
    entity_type: str
    label: str
    source_provenance: str
    confidence_score: float = 0.85
    valid_from_iso: Optional[str] = None
    valid_to_iso: Optional[str] = None
    tenant_id: str = "default"
    role: str = "ENGINEER"


class EquityAnalysisRequest(BaseModel):
    ticker: str
    fcf_usd: float
    growth_rate_pct: float
    wacc_pct: float
    terminal_growth_pct: float
    shares_outstanding: float
    peer_ev_ebitda: float
    ebitda_usd: float
    precedent_multiple_ev_ebitda: float
    net_debt_usd: float = 0.0
    source: str = "FUNDAMENTAL_FILINGS_SANDBOX"


class FXAnalysisRequest(BaseModel):
    pair: str
    spot_rate: float
    base_rate_pct: float
    quote_rate_pct: float
    horizon_days: int = 90
    vol_30d_pct: float = 4.0


class CommodityAnalysisRequest(BaseModel):
    commodity: str
    spot_usd: float
    forward_3m_usd: float
    inventory_days: float


class QuantBacktestRequest(BaseModel):
    strategy_id: str
    bars: List[Dict[str, Any]]
    propose_live_trade_usd: float = 0.0
    tenant_id: str = "default"
    role: str = "ANALYST"


class N8nValidateRequest(BaseModel):
    workflow: Dict[str, Any]


class FDEWorkspaceCreateRequest(BaseModel):
    customer_name: str = Field(..., min_length=1, max_length=200)
    tenant_id: str = "default"
    role: str = "FDE_ENGINEER"


class VentureBlueprintRequest(BaseModel):
    venture_name: str
    category: str
    tam_usd: float
    sam_usd: float
    som_realistically_obtainable_usd: float
    arpu_monthly_usd: float
    cac_usd: float


class CareerVerifyClaimRequest(BaseModel):
    claim: str = Field(..., min_length=1, max_length=500)


class MonteCarloRequest(BaseModel):
    s0: float = 100.0
    mu: float = 0.08
    sigma: float = 0.20
    years: float = 1.0
    paths: int = Field(default=500, ge=10, le=20000)
    seed: int = 42


class MM1QueueRequest(BaseModel):
    arrival_rate: float = 8.0
    service_rate: float = 12.0


class FabricBuildRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ANALYST"
    propose_allocation_usd: float = 0.0
    include_ast_heal: bool = False


class LifeWayExecuteRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ANALYST"
    custom_prompt: Optional[str] = None


class BangaloreDoEverythingRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ANALYST"
    founder_company: str = "Bengaluru Sovereign Megacorp"
    propose_gcc_capex_gate: bool = True


class AutomationRunRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ANALYST"
    measured_hours: float = 0.5
    stage_external_dispatch: bool = False
    simulate_terminal_failure: bool = False


class AutomationBuildRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ANALYST"


class ApexMakeEverythingRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ANALYST"
    founder_company: str = "Aditya Sovereign Apex Empire"


class SQLQueryRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ANALYST"
    sql: str


class NLSQLRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ANALYST"
    question: str


class RAGIngestRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ADMIN"
    department: str = "ops"
    filename: str
    content: str


class RAGQueryRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ANALYST"
    department: str = "ops"
    question: str
    top_k: int = 5


class KernelDispatchRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "OPERATOR"
    mission_type: str = "BRANDOPS_AUDIT"
    goal: str
    requires_approval: bool = True
    max_cost_usd: float = 0.25
    simulate_crash_after_step: Optional[int] = None


class ApprovalDecisionRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ADMIN"
    decision: str
    note: str = ""


class BrandOpsAuditRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "OPERATOR"
    campaign_id: Optional[str] = None
    department: str = "ops"


class GoalsActionRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ADMIN"
    mode: str = "offline_curated"


class GoalsKPIRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ADMIN"
    week_start: str
    unaided_code_hours: float
    sql_dsa_solved: int = 0
    github_commits: int = 0
    precision_outreach_sent: int = 0
    interviews_completed: int = 0
    study_gpa_score: float = 0.0
    savings_rate_pct: float = 0.0


class GoalsDebriefRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ADMIN"
    company: str
    round_type: str
    questions_asked: List[str] = Field(default_factory=list)
    self_score: int = 7
    weakness_exposed: str = ""
    remediation_task: str = ""


class GoalsNetWorthRequest(BaseModel):
    tenant_id: str = "default"
    role: str = "ADMIN"
    snapshot_month: str
    gross_monthly_inr: float
    net_monthly_inr: float
    emergency_fund_inr: float
    liquid_investments_inr: float
    total_debt_inr: float = 0.0


# ---------------------------------------------------------------------------
# Security Helpers
# ---------------------------------------------------------------------------

def _parse_role(role_raw: str) -> Role:
    try:
        return Role(role_raw.strip().upper())
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=f"Invalid RBAC role: {role_raw!r}") from exc


def _build_ctx(tenant_id: str, role_raw: str, actor_id: str = "api") -> TenantContext:
    return TenantContext(tenant_id=tenant_id, actor_id=actor_id, role=_parse_role(role_raw))


def _guarded(fn: Callable[[], Any]) -> Any:
    try:
        return fn()
    except AtlasPermissionError as exc:
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    except PermissionError as exc:
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    except AtlasRateLimitError as exc:
        raise HTTPException(status_code=429, detail=str(exc)) from exc
    except (LookAheadBiasError, SQLSecurityError, KernelBudgetExceededError, ValueError, KeyError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


# ---------------------------------------------------------------------------
# Router Factory
# ---------------------------------------------------------------------------

def get_atlas_router() -> APIRouter:
    """Build complete FastAPI router exposing all OMEGA ATLAS + Level-10 + OMEGA-GOALS subsystems."""
    router = APIRouter(prefix="/atlas", tags=["OMEGA ATLAS"])
    cmd = OmegaCommandCenter()
    fabric = UniverseHyperFabric(command_center=cmd)
    life300 = DailyLifePlaybookEngine(agent_os=cmd.agent_os)
    blr_sovereign = BangaloreSovereignEngine(command_center=cmd)
    automations = SovereignAutomationEngine(ops_engine=cmd.ops, security=cmd.security)
    sql_eng = VerifiedSQLEngine(security=cmd.security)
    rag_eng = HybridRAGEngine(security=cmd.security)
    kernel = DurableAgentKernel(security=cmd.security)
    brandops = BrandOpsEngine(sql_engine=sql_eng, rag_engine=rag_eng, kernel=kernel)
    eval_suite = EvalRedTeamSuite(sql_engine=sql_eng, rag_engine=rag_eng, kernel=kernel)
    goals = OmegaGoalsEngine(security=cmd.security)

    # 1. Command Center Status & Q&A
    @router.get("/command/status")
    def atlas_status(
        tenant_id: str = Query(default="default"),
        role: str = Query(default="ANALYST"),
    ) -> Dict[str, Any]:
        ctx = _build_ctx(tenant_id, role)
        return _guarded(lambda: cmd.get_status_snapshot(ctx))

    @router.post("/command/ask")
    def atlas_ask(body: AskRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(lambda: cmd.ask(ctx=ctx, question=body.question))

    # 2. Agent OS & Tool Registry
    @router.get("/agents")
    def list_agents() -> Dict[str, Any]:
        agents = [a.to_dict() for a in cmd.agent_os.list_agents()]
        return {"total_agents": len(agents), "agents": agents}

    @router.get("/tools")
    def list_tools() -> Dict[str, Any]:
        tools = []
        for t in cmd.tools.list_tools():
            d = asdict(t)
            d["permission_level"] = t.permission_level.value
            tools.append(d)
        return {"total_tools": len(tools), "tools": tools}

    @router.post("/agents/execute")
    def execute_agent(body: AgentExecuteRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role, actor_id=body.actor_id)
        return _guarded(
            lambda: cmd.agent_os.execute_agent_task(
                ctx=ctx,
                role_name=body.role_name,
                prompt=body.prompt,
                requested_tool=body.requested_tool,
                tool_payload=body.tool_payload,
            )
        )

    # 3. World Research & Temporal Knowledge Graph
    @router.get("/research/sources")
    def research_sources(
        discipline: Optional[str] = Query(default=None),
        limit: int = Query(default=50, ge=1, le=200),
    ) -> Dict[str, Any]:
        sources = [asdict(s) for s in cmd.academic_registry.list_sources(discipline=discipline, limit=limit)]
        return {"returned": len(sources), "sources": sources}

    @router.post("/research/synthesize")
    def synthesize_research(body: ResearchSynthesizeRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(
            lambda: (
                cmd.security.authorize(ctx, Permission.ANALYZE),
                cmd.research.synthesize_research(query=body.query, documents=body.documents),
            )[1]
        )

    @router.post("/knowledge/node")
    def upsert_knowledge_node(body: KnowledgeNodeRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)

        def _op() -> Dict[str, Any]:
            cmd.security.authorize(ctx, Permission.WRITE_WORKSPACE)
            etype = EntityType(body.entity_type.strip().upper())
            vf = dt.datetime.fromisoformat(body.valid_from_iso) if body.valid_from_iso else None
            vt = dt.datetime.fromisoformat(body.valid_to_iso) if body.valid_to_iso else None
            node = cmd.knowledge_graph.upsert_node(
                node_id=body.node_id,
                entity_type=etype,
                label=body.label,
                source_provenance=body.source_provenance,
                confidence_score=body.confidence_score,
                valid_from=vf,
                valid_to=vt,
                tenant_scope=body.tenant_id,
            )
            return node.to_dict()

        return _guarded(_op)

    @router.get("/knowledge/as-of")
    def query_knowledge_as_of(
        as_of_iso: Optional[str] = Query(default=None),
        entity_type: Optional[str] = Query(default=None),
    ) -> Dict[str, Any]:
        def _op() -> Dict[str, Any]:
            ts = dt.datetime.fromisoformat(as_of_iso) if as_of_iso else dt.datetime.now(dt.timezone.utc)
            etype = EntityType(entity_type.strip().upper()) if entity_type else None
            nodes = [n.to_dict() for n in cmd.knowledge_graph.query_as_of(as_of=ts, entity_type=etype)]
            return {"as_of": ts.isoformat(), "count": len(nodes), "nodes": nodes}

        return _guarded(_op)

    # 4. Financial Engine & Bias-Free Quant Lab
    @router.get("/finance/snapshot")
    def finance_snapshot() -> Dict[str, Any]:
        return cmd.finance.multi_asset_snapshot()

    @router.post("/finance/equity")
    def analyze_equity(body: EquityAnalysisRequest) -> Dict[str, Any]:
        return _guarded(lambda: cmd.finance.analyze_equity(**body.model_dump()))

    @router.post("/finance/fx")
    def analyze_fx(body: FXAnalysisRequest) -> Dict[str, Any]:
        return _guarded(lambda: cmd.finance.analyze_fx(**body.model_dump()))

    @router.post("/finance/commodity")
    def analyze_commodity(body: CommodityAnalysisRequest) -> Dict[str, Any]:
        return _guarded(lambda: cmd.finance.analyze_commodity(**body.model_dump()))

    @router.post("/quant/backtest")
    def quant_backtest(body: QuantBacktestRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)

        def _op() -> Dict[str, Any]:
            cmd.security.authorize(ctx, Permission.EXECUTE_SANDBOX)
            return cmd.quant_lab.run_walkforward_backtest(
                strategy_id=body.strategy_id,
                bars=body.bars,
                propose_live_trade_usd=body.propose_live_trade_usd,
                ctx=ctx,
            )

        return _guarded(_op)

    # 5. AI Operations Workforce & 12-Stage FDE Workbench
    @router.get("/ops/templates")
    def list_ops_templates() -> Dict[str, Any]:
        tpls = [asdict(t) for t in cmd.ops.list_templates()]
        return {"total_templates": len(tpls), "templates": tpls}

    @router.post("/ops/validate-n8n")
    def validate_n8n(body: N8nValidateRequest) -> Dict[str, Any]:
        return cmd.ops.validate_n8n_workflow(body.workflow)

    @router.get("/fde/workspaces")
    def list_fde_workspaces(
        tenant_id: str = Query(default="default"),
        role: str = Query(default="ANALYST"),
    ) -> Dict[str, Any]:
        ctx = _build_ctx(tenant_id, role)
        return _guarded(
            lambda: (
                cmd.security.authorize(ctx, Permission.READ),
                {"workspaces": [w.to_dict() for w in cmd.fde.list_workspaces(tenant_id)]},
            )[1]
        )

    @router.post("/fde/workspaces")
    def create_fde_workspace(body: FDEWorkspaceCreateRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)

        def _op() -> Dict[str, Any]:
            cmd.security.authorize(ctx, Permission.WRITE_WORKSPACE)
            return cmd.fde.create_workspace(tenant_id=body.tenant_id, customer_name=body.customer_name).to_dict()

        return _guarded(_op)

    # 6. Venture Studio, Company Intel, CareerHub Truth & Math Lab
    @router.get("/venture/categories")
    def venture_categories() -> Dict[str, Any]:
        cats = list(cmd.venture.list_categories())
        return {"total_categories": len(cats), "categories": cats}

    @router.post("/venture/blueprint")
    def create_venture_blueprint(body: VentureBlueprintRequest) -> Dict[str, Any]:
        return _guarded(lambda: cmd.venture.create_blueprint(**body.model_dump()))

    @router.get("/companies/search")
    def search_companies(
        query: Optional[str] = Query(default=None),
        sector: Optional[str] = Query(default=None),
        limit: int = Query(default=15, ge=1, le=100),
    ) -> Dict[str, Any]:
        items = cmd.companies.search_companies(query=query, sector=sector, limit=limit)
        return {"total_indexed": cmd.companies.total_indexed(), "returned": len(items), "companies": items}

    @router.get("/career/truth")
    def career_truth_profile() -> Dict[str, Any]:
        return cmd.career_hub.get_verified_candidate_summary()

    @router.post("/career/verify-claim")
    def verify_career_claim(body: CareerVerifyClaimRequest) -> Dict[str, Any]:
        return cmd.career_hub.verify_claim_against_truth_layer(claim=body.claim)

    @router.post("/math/monte-carlo")
    def math_monte_carlo(body: MonteCarloRequest) -> Dict[str, Any]:
        return _guarded(lambda: cmd.math_lab.run_monte_carlo_gbm(**body.model_dump()))

    @router.post("/math/mm1-queue")
    def math_mm1_queue(body: MM1QueueRequest) -> Dict[str, Any]:
        return _guarded(lambda: cmd.math_lab.analyze_mm1_queue(**body.model_dump()))

    # 7. Security Audit Log
    @router.get("/security/audit")
    def security_audit(
        tenant_id: str = Query(default="default"),
        role: str = Query(default="ADMIN"),
        limit: int = Query(default=50, ge=1, le=200),
    ) -> Dict[str, Any]:
        ctx = _build_ctx(tenant_id, role)
        return _guarded(
            lambda: (
                cmd.security.authorize(ctx, Permission.READ),
                {"events": cmd.security.list_audit_events(ctx, limit=limit)},
            )[1]
        )

    # 8. Universe Hyper-Fabric ("Build Everything, Use Everything")
    @router.get("/fabric/dev-universe")
    def fabric_dev_universe(
        q: Optional[str] = Query(default="python"),
        limit: int = Query(default=10, ge=1, le=100),
    ) -> Dict[str, Any]:
        return fabric.search_dev_universe(query=q, limit=limit)

    @router.get("/fabric/ledger")
    def fabric_ledger() -> Dict[str, Any]:
        return fabric.read_ledger_telemetry()

    @router.post("/fabric/build-everything")
    def fabric_build_everything(body: FabricBuildRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(
            lambda: fabric.build_and_use_everything(
                ctx=ctx,
                propose_allocation_usd=body.propose_allocation_usd,
                include_ast_heal=body.include_ast_heal,
            )
        )

    # 9. 300 Ways to Use Everything in Day-to-Day Life
    @router.get("/life300")
    def list_life300(
        query: Optional[str] = Query(default=None),
        domain: Optional[str] = Query(default=None),
        cadence: Optional[str] = Query(default=None),
        limit: int = Query(default=50, ge=1, le=300),
    ) -> Dict[str, Any]:
        ways = life300.search(query=query, domain_code=domain, cadence=cadence, limit=limit)
        return {
            "total_ways": len(DAILY_LIFE_300_CATALOG),
            "returned": len(ways),
            "domains": life300.list_domains(),
            "ways": [w.to_dict() for w in ways],
        }

    @router.get("/life300/routine")
    def life300_routine(
        tenant_id: str = Query(default="default"),
        role: str = Query(default="ANALYST"),
    ) -> Dict[str, Any]:
        ctx = _build_ctx(tenant_id, role)
        return _guarded(lambda: life300.build_daily_routine(ctx=ctx))

    @router.post("/life300/{way_id}/execute")
    def execute_life300_way(way_id: str, body: LifeWayExecuteRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(lambda: life300.execute_way(ctx=ctx, way_id=way_id, custom_prompt=body.custom_prompt))

    # 10. Sovereign Bengaluru V200M Prompt & City Execution Engine
    @router.get("/bangalore/prompt")
    def bangalore_prompt(
        fmt: str = Query(default="markdown"),
        founder_company: str = Query(default="Bengaluru Sovereign Megacorp"),
        include_body: bool = Query(default=False),
    ) -> Dict[str, Any]:
        def _op() -> Dict[str, Any]:
            res = compile_bangalore_sovereign_prompt(fmt=fmt, founder_company=founder_company)
            if not include_body:
                res = {k: v for k, v in res.items() if k != "content"}
            return res

        return _guarded(_op)

    @router.post("/bangalore/do-everything")
    def bangalore_do_everything(body: BangaloreDoEverythingRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(
            lambda: blr_sovereign.execute_all(
                ctx=ctx,
                founder_company=body.founder_company,
                propose_gcc_capex_gate=body.propose_gcc_capex_gate,
            )
        )

    # 11. Sovereign Automations Suite (60 n8n Workflows, CI YAML, DAG Runner & DLQ)
    @router.get("/automations")
    def list_automations(tenant_id: str = Query(default="default")) -> Dict[str, Any]:
        items = [b.to_dict() for b in AUTOMATION_BLUEPRINTS_60]
        return {
            "total_automations": len(items),
            "dlq_count": len(automations.list_dlq(tenant_id)),
            "automations": items,
        }

    @router.post("/automations/{automation_id}/run")
    def run_automation(automation_id: str, body: AutomationRunRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(
            lambda: automations.run_automation(
                ctx=ctx,
                automation_id=automation_id,
                measured_hours=body.measured_hours,
                stage_external_dispatch=body.stage_external_dispatch,
                simulate_terminal_failure=body.simulate_terminal_failure,
            )
        )

    @router.post("/automations/dlq/{dlq_id}/replay")
    def replay_automation_dlq(dlq_id: str, body: AutomationBuildRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(lambda: automations.replay_dlq(ctx=ctx, dlq_id=dlq_id))

    @router.post("/automations/build-everything")
    def build_everything_automations(body: AutomationBuildRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(lambda: automations.build_everything(ctx=ctx))

    # 12. V1,000,000,000.0 Unified Apex Master Prompt & 60-Workflow Empire
    @router.get("/apex/prompt")
    def apex_billion_prompt(
        fmt: str = Query(default="markdown"),
        founder_company: str = Query(default="Aditya Sovereign Apex Empire"),
        include_body: bool = Query(default=False),
    ) -> Dict[str, Any]:
        def _op() -> Dict[str, Any]:
            res = compile_apex_billion_prompt(fmt=fmt, founder_company=founder_company)
            if not include_body:
                res = {k: v for k, v in res.items() if k != "content"}
            return res

        return _guarded(_op)

    @router.post("/apex/make-everything")
    def apex_make_everything(body: ApexMakeEverythingRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(
            lambda: make_everything_apex(
                ctx=ctx,
                founder_company=body.founder_company,
            )
        )

    # 13. Engine 1 Level-10 Verified Text-to-SQL & RRF Company Graph
    @router.post("/sql/query")
    def atlas_sql_query(body: SQLQueryRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(lambda: sql_eng.execute_readonly_sql(ctx=ctx, sql=body.sql))

    @router.post("/sql/nl")
    def atlas_sql_nl(body: NLSQLRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(lambda: sql_eng.nl_to_sql_query(ctx=ctx, question=body.question))

    @router.get("/sql/search")
    def atlas_sql_hybrid_search(
        q: str = Query(default="AI Bengaluru"),
        tenant_id: str = Query(default="default"),
        role: str = Query(default="ANALYST"),
        limit: int = Query(default=10, ge=1, le=100),
    ) -> Dict[str, Any]:
        ctx = _build_ctx(tenant_id, role)
        return _guarded(lambda: sql_eng.hybrid_company_search(ctx=ctx, query=q, limit=limit))

    # 14. Engine 4 Hybrid Citation-Grounded RAG
    @router.post("/rag/ingest")
    def atlas_rag_ingest(body: RAGIngestRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(
            lambda: rag_eng.ingest_document(
                ctx=ctx,
                department=body.department,
                filename=body.filename,
                content=body.content,
            )
        )

    @router.post("/rag/query")
    def atlas_rag_query(body: RAGQueryRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(
            lambda: rag_eng.query(
                ctx=ctx,
                department=body.department,
                question=body.question,
                top_k=body.top_k,
            )
        )

    # 15. Engine 2 Durable Kernel, HITL Approval & Tamper-Evident Chain
    @router.post("/runs/launch")
    def atlas_kernel_launch(body: KernelDispatchRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(
            lambda: kernel.dispatch_run(
                ctx=ctx,
                mission_type=body.mission_type,
                goal=body.goal,
                requires_approval=body.requires_approval,
                max_cost_usd=body.max_cost_usd,
                simulate_crash_after_step=body.simulate_crash_after_step,
            )
        )

    @router.post("/runs/{run_id}/resume")
    def atlas_kernel_resume(run_id: str, body: AutomationBuildRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(lambda: kernel.resume_run(ctx=ctx, run_id=run_id))

    @router.get("/runs/{run_id}/replay")
    def atlas_kernel_replay(
        run_id: str,
        tenant_id: str = Query(default="default"),
        role: str = Query(default="ANALYST"),
    ) -> Dict[str, Any]:
        ctx = _build_ctx(tenant_id, role)
        return _guarded(lambda: kernel.get_replay_timeline(ctx=ctx, run_id=run_id))

    @router.get("/runs/{run_id}/export-bundle")
    def atlas_kernel_export_bundle(
        run_id: str,
        tenant_id: str = Query(default="default"),
        role: str = Query(default="ANALYST"),
    ) -> Dict[str, Any]:
        ctx = _build_ctx(tenant_id, role)
        return _guarded(lambda: kernel.export_replay_bundle(ctx=ctx, run_id=run_id))

    @router.post("/approvals/{approval_id}/decide")
    def atlas_decide_approval(approval_id: str, body: ApprovalDecisionRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(
            lambda: kernel.decide_approval(
                ctx=ctx,
                approval_id=approval_id,
                decision=body.decision,
                note=body.note,
            )
        )

    @router.get("/audit/verify-chain")
    def atlas_verify_chain() -> Dict[str, Any]:
        return kernel.verify_audit_chain()

    # 16. Engine 5 BrandOps & Engine 6 100-Case Eval / OWASP Red-Team
    @router.post("/brandops/audit")
    def atlas_brandops_audit(body: BrandOpsAuditRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(lambda: brandops.run_campaign_risk_audit(ctx=ctx, campaign_id=body.campaign_id))

    @router.post("/brandops/rfq")
    def atlas_brandops_rfq(body: BrandOpsAuditRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(lambda: brandops.run_vendor_rfq_comparison(ctx=ctx, department=body.department))

    @router.get("/brandops/gtm")
    def atlas_brandops_gtm(
        q: str = Query(default="FinTech Bengaluru"),
        tenant_id: str = Query(default="default"),
        role: str = Query(default="ANALYST"),
    ) -> Dict[str, Any]:
        ctx = _build_ctx(tenant_id, role)
        return _guarded(lambda: brandops.run_target_account_gtm_dossier(ctx=ctx, query=q))

    @router.get("/evals/run")
    def atlas_evals_run() -> Dict[str, Any]:
        return eval_suite.run_full_suite()

    # 17. Engine 7 OMEGA-GOALS Personal Goal, Job Scout & Coach OS
    @router.get("/goals/overview")
    def atlas_goals_overview(
        tenant_id: str = Query(default="default"),
        role: str = Query(default="ANALYST"),
    ) -> Dict[str, Any]:
        ctx = _build_ctx(tenant_id, role)
        return _guarded(lambda: goals.get_overview(ctx=ctx))

    @router.post("/goals/scout")
    def atlas_goals_scout(body: GoalsActionRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(lambda: goals.scout_jobs(ctx=ctx, mode=body.mode))

    @router.post("/goals/kpi")
    def atlas_goals_kpi(body: GoalsKPIRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(
            lambda: goals.log_weekly_kpi(
                ctx=ctx,
                week_start=body.week_start,
                unaided_code_hours=body.unaided_code_hours,
                sql_dsa_solved=body.sql_dsa_solved,
                github_commits=body.github_commits,
                precision_outreach_sent=body.precision_outreach_sent,
                interviews_completed=body.interviews_completed,
                study_gpa_score=body.study_gpa_score,
                savings_rate_pct=body.savings_rate_pct,
            )
        )

    @router.post("/goals/debrief")
    def atlas_goals_debrief(body: GoalsDebriefRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(
            lambda: goals.record_interview_debrief(
                ctx=ctx,
                company=body.company,
                round_type=body.round_type,
                questions_asked=body.questions_asked,
                self_score=body.self_score,
                weakness_exposed=body.weakness_exposed,
                remediation_task=body.remediation_task,
            )
        )

    @router.post("/goals/networth")
    def atlas_goals_networth(body: GoalsNetWorthRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(
            lambda: goals.record_net_worth(
                ctx=ctx,
                snapshot_month=body.snapshot_month,
                gross_monthly_inr=body.gross_monthly_inr,
                net_monthly_inr=body.net_monthly_inr,
                emergency_fund_inr=body.emergency_fund_inr,
                liquid_investments_inr=body.liquid_investments_inr,
                total_debt_inr=body.total_debt_inr,
            )
        )

    @router.post("/goals/weekly-review")
    def atlas_goals_weekly_review(body: GoalsActionRequest) -> Dict[str, Any]:
        ctx = _build_ctx(body.tenant_id, body.role)
        return _guarded(lambda: goals.run_weekly_coach_review(ctx=ctx))

    return router


# ---------------------------------------------------------------------------
# Standalone HTML Console
# ---------------------------------------------------------------------------

def render_atlas_html_response() -> HTMLResponse:
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>OMEGA ATLAS — Command Console</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{background:#0a0e17;color:#e0e6f0;font-family:'Segoe UI',Consolas,monospace;padding:2rem}
h1{text-align:center;font-size:1.8rem;letter-spacing:.25em;color:#00ffc8;margin-bottom:.5rem}
h2{text-align:center;font-size:.85rem;color:#7c869a;margin-bottom:2rem;letter-spacing:.12em}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:1rem;max-width:1200px;margin:0 auto}
.card{background:#12182a;border:1px solid #1f2b40;border-radius:10px;padding:1.1rem 1.3rem}
.card h3{color:#00ffc8;font-size:.75rem;text-transform:uppercase;letter-spacing:.1em;margin-bottom:.5rem}
.metric{font-size:1.55rem;font-weight:700;color:#fff}
.sub{font-size:.7rem;color:#5a6b80;margin-top:.25rem}
.panel{max-width:1200px;margin:2rem auto 0;background:#12182a;border:1px solid #1f2b40;border-radius:10px;padding:1.25rem}
.panel h3{color:#00ffc8;font-size:.85rem;letter-spacing:.12em;text-transform:uppercase;margin-bottom:.8rem}
.tabs{display:flex;flex-wrap:wrap;gap:.5rem;margin-bottom:1rem}
.tabs button{background:#192238;color:#c7d2e6;border:1px solid #2b3b5a;border-radius:6px;padding:.45rem 1rem;font-size:.78rem;cursor:pointer}
.tabs button:hover{border-color:#00ffc8;color:#00ffc8}
textarea{width:100%;background:#0d1322;color:#e0e6f0;border:1px solid #1f2b40;border-radius:8px;padding:.8rem;font-size:.85rem;resize:vertical;min-height:60px}
button.primary{margin-top:.6rem;background:#00ffc8;color:#0a0e17;border:none;border-radius:6px;padding:.5rem 1.6rem;font-weight:700;cursor:pointer}
pre.out{margin-top:1rem;background:#0d1322;border:1px solid #1f2b40;border-radius:8px;padding:1rem;font-size:.78rem;white-space:pre-wrap;max-height:360px;overflow:auto}
footer{text-align:center;margin-top:3rem;color:#3a4556;font-size:.7rem}
</style>
</head>
<body>
<h1>OMEGA ATLAS</h1>
<h2>UNIVERSAL INTELLIGENCE · AGENTIC EXECUTION · BUSINESS &amp; FINANCIAL OPERATING SYSTEM</h2>
<div class="grid" id="metrics"></div>

<div class="panel">
  <h3>Subsystem Explorers</h3>
  <div class="tabs">
    <button onclick="inspectEndpoint('/api/v1/atlas/agents')">25 Specialized Agents</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/tools')">22+ Tool Registry</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/finance/snapshot')">Multi-Asset Snapshot</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/ops/templates')">15 AI Ops Templates</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/venture/categories')">13 Venture Categories</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/career/truth')">Candidate Truth Layer</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/fabric/dev-universe?q=fastapi&limit=5')">DevUniverse (44.9k FTS5)</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/fabric/ledger')">SQLite Revenue Ledger</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/life300?limit=25')">300 Daily Life Ways</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/life300/routine')">Today's 6-Block Routine</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/bangalore/prompt?fmt=markdown&include_body=false')">Bengaluru V200M Prompt</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/automations')">60 Automations (n8n)</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/apex/prompt?fmt=markdown&include_body=false')">Apex V1B Master Prompt</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/evals/run')">100-Case Eval &amp; RedTeam</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/goals/overview')">OMEGA-GOALS Horizon</button>
    <button onclick="inspectEndpoint('/api/v1/atlas/audit/verify-chain')">SHA-256 Audit Chain</button>
    <button onclick="runBuildEverything()">Build &amp; Use Everything</button>
  </div>
  <pre class="out" id="inspector-out">Select any subsystem tab above to inspect live telemetry.</pre>
</div>

<div class="panel" id="qa">
  <h3>Natural-Language Command Center Q&amp;A</h3>
  <textarea id="q" placeholder="Ask OMEGA ATLAS anything — bond risk, company intelligence, agent status…"></textarea>
  <button class="primary" onclick="askAtlas()">ASK ATLAS</button>
  <pre class="out" id="qa-result" style="display:none"></pre>
</div>

<footer>CASHFLOW INFINITY: OMNIVERSE — OMEGA ATLAS v1.0.0</footer>
<script>
async function load(){
  try{
    const r=await fetch('/api/v1/atlas/command/status');
    const d=await r.json();
    const g=document.getElementById('metrics');
    const mkt=d.market_snapshot||{};
    const cards=[
      ['AGENTS',d.agents_count,'Least-privilege via OmniRoute'],
      ['TOOLS',d.registered_tools_count,'Registered in Tool Registry'],
      ['OPS TEMPLATES',d.ops_templates_count,'Workflow automation templates'],
      ['VENTURE CATS',d.venture_categories_count,'Startup studio categories'],
      ['COMPANIES',d.companies_indexed_count,'Global top-1000 indexed'],
      ['ACADEMIC SRC',d.academic_sources_count,'University research sources'],
      ['APPROVALS',d.pending_approvals_count,'Pending Security Governor'],
      ['BOND 10Y DUR',(mkt.bond_10y_mod_dur??'—')+'y','Money BEY '+(mkt.money_tbill_bey_pct??'—')+'% | Perp '+(mkt.crypto_basis_apr_pct??'—')+'%'],
    ];
    g.textContent='';
    for(const [t,v,s] of cards){
      const card=document.createElement('div');card.className='card';
      const h3=document.createElement('h3');h3.textContent=t;
      const m=document.createElement('div');m.className='metric';m.textContent=String(v??'—');
      const sub=document.createElement('div');sub.className='sub';sub.textContent=s;
      card.append(h3,m,sub);g.appendChild(card);
    }
  }catch(e){console.error(e)}
}
async function inspectEndpoint(url){
  const box=document.getElementById('inspector-out');
  box.textContent='Loading '+url+' …';
  try{
    const r=await fetch(url);
    const d=await r.json();
    box.textContent=JSON.stringify(d,null,2);
  }catch(e){box.textContent='Error: '+e.message}
}
async function runBuildEverything(){
  const box=document.getElementById('inspector-out');
  box.textContent='Executing Universe Hyper-Fabric across all 12+ engines…';
  try{
    const r=await fetch('/api/v1/atlas/fabric/build-everything',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({role:'ANALYST'})});
    const d=await r.json();
    box.textContent=JSON.stringify(d,null,2);
  }catch(e){box.textContent='Error: '+e.message}
}
async function askAtlas(){
  const q=document.getElementById('q').value;if(!q)return;
  const box=document.getElementById('qa-result');
  box.style.display='block';box.textContent='Thinking…';
  try{
    const r=await fetch('/api/v1/atlas/command/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question:q})});
    const d=await r.json();
    box.textContent=JSON.stringify(d,null,2);
  }catch(e){box.textContent='Error: '+e.message}
}
load();
</script>
</body>
</html>"""
    return HTMLResponse(content=html)


def render_goals_html_response() -> HTMLResponse:
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>OMEGA-GOALS — Personal Career, Skill &amp; Wealth OS</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{background:#090d16;color:#e2e8f0;font-family:'Segoe UI',Consolas,monospace;padding:2rem}
h1{color:#38bdf8;letter-spacing:.18em;font-size:1.55rem;margin-bottom:.35rem}
.sub{color:#64748b;font-size:.8rem;margin-bottom:1.5rem}
.panel{background:#111827;border:1px solid #1e293b;border-radius:10px;padding:1.25rem;margin-bottom:1.25rem}
button{background:#0284c7;color:#fff;border:none;border-radius:6px;padding:.5rem 1rem;margin-right:.5rem;cursor:pointer;font-size:.8rem}
pre{background:#070a12;border:1px solid #1e293b;border-radius:8px;padding:1rem;font-size:.78rem;white-space:pre-wrap;max-height:460px;overflow:auto;margin-top:.75rem}
</style>
</head>
<body>
<h1>OMEGA-GOALS (ENGINE 7)</h1>
<p class="sub">30D–30Y HORIZON TRACKER · LIVE BENGALURU JOB SCOUT · SKILL MATRIX · LIQUID NET WORTH · WEEKLY COACH</p>
<div class="panel">
  <button onclick="loadGoals()">Refresh Overview</button>
  <button onclick="runScout()">Scout Bengaluru AI Roles</button>
  <button onclick="runCoach()">Run Weekly Coach Audit</button>
  <pre id="out">Loading OMEGA-GOALS telemetry…</pre>
</div>
<script>
async function loadGoals(){const r=await fetch('/api/v1/atlas/goals/overview');document.getElementById('out').textContent=JSON.stringify(await r.json(),null,2);}
async function runScout(){const r=await fetch('/api/v1/atlas/goals/scout',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({role:'ADMIN'})});document.getElementById('out').textContent=JSON.stringify(await r.json(),null,2);}
async function runCoach(){const r=await fetch('/api/v1/atlas/goals/weekly-review',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({role:'ADMIN'})});document.getElementById('out').textContent=JSON.stringify(await r.json(),null,2);}
loadGoals();
</script>
</body>
</html>"""
    return HTMLResponse(content=html)


def render_evals_html_response() -> HTMLResponse:
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>OMEGA-OS Evals &amp; OWASP Red-Team Scorecard</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{background:#090d16;color:#e2e8f0;font-family:'Segoe UI',Consolas,monospace;padding:2rem}
h1{color:#10b981;letter-spacing:.18em;font-size:1.55rem;margin-bottom:.35rem}
.sub{color:#64748b;font-size:.8rem;margin-bottom:1.5rem}
.panel{background:#111827;border:1px solid #1e293b;border-radius:10px;padding:1.25rem}
button{background:#10b981;color:#052e16;font-weight:700;border:none;border-radius:6px;padding:.5rem 1.2rem;cursor:pointer}
pre{background:#070a12;border:1px solid #1e293b;border-radius:8px;padding:1rem;font-size:.78rem;white-space:pre-wrap;max-height:520px;overflow:auto;margin-top:.75rem}
</style>
</head>
<body>
<h1>OMEGA-OS 100-CASE EVAL &amp; OWASP RED-TEAM</h1>
<p class="sub">DETERMINISTIC SAFETY GATES · SQL AST BLOCK RATE · HITL ENFORCEMENT · CROSS-TENANT RBAC · CRASH RESUME</p>
<div class="panel">
  <button onclick="runEvals()">Execute 100-Case Benchmark Suite</button>
  <pre id="out">Loading verified benchmark suite…</pre>
</div>
<script>
async function runEvals(){const r=await fetch('/api/v1/atlas/evals/run');document.getElementById('out').textContent=JSON.stringify(await r.json(),null,2);}
runEvals();
</script>
</body>
</html>"""
    return HTMLResponse(content=html)
