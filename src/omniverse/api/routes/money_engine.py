"""FastAPI routes & HTML Cockpit for THE GLOBAL MONEY ENGINE (ADR-0009)."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from omniverse.global_money.automation import BusinessAutomationArchitect
from omniverse.global_money.benchmarks import GlobalBenchmarkDatabase
from omniverse.global_money.calculator import (
    PROFIT_LADDER_LEVELS,
    DailyProfitCalculator,
)
from omniverse.global_money.dashboard import FinancialLedgerDashboard
from omniverse.global_money.deliverables import GlobalMoneyDeliverablesBuilder
from omniverse.global_money.models import LedgerEntryInput, UnitEconomicsInput
from omniverse.global_money.opportunities import (
    OPPORTUNITY_FILTER_LENSES,
    OpportunityDatabase,
)
from omniverse.global_money.prompt_compiler import compile_global_money_master_prompt
from omniverse.global_money.universe_and_geo import GlobalMoneyMapEngine
from omniverse.omega_atlas.security import Role, TenantContext


class UnitEconomicsRequest(BaseModel):
    model_name: str = Field(default="AI Workflow Retainer", min_length=1, max_length=160)
    initial_investment_inr: float = 10_000.0
    startup_costs_inr: float = 5_000.0
    monthly_fixed_expenses_inr: float = 10_000.0
    variable_cost_per_unit_inr: float = 2_500.0
    selling_price_inr: float = 15_000.0
    monthly_units_sold: int = 10
    cac_inr: float = 1_500.0
    is_recurring: bool = True
    tax_mode: str = "NEW_REGIME"


class LedgerRecordRequest(BaseModel):
    cadence_date: str
    stream_name: str
    entry_type: str = "REVENUE_COLLECTED"
    amount_inr: float
    direct_cost_inr: float = 0.0
    opex_inr: float = 0.0
    tax_reserve_inr: float = 0.0
    owner_draw_inr: float = 0.0
    salary_inr: float = 0.0
    investment_income_inr: float = 0.0
    personal_expense_inr: float = 0.0
    investment_contrib_inr: float = 0.0
    debt_payment_inr: float = 0.0
    customer_count: int = 0
    orders_count: int = 0
    leads_count: int = 0
    is_settled_cash: bool = True
    notes: str = ""


class BuildEverythingRequest(BaseModel):
    docs_dir: str = "docs/global_money_engine"
    dist_dir: str = "dist/global_money_engine"
    export_prompts: bool = False


def get_money_engine_router() -> APIRouter:
    """Build FastAPI router exposing ₹1->₹1L/day calculator, benchmarks, opportunities, workflows & ledger."""
    router = APIRouter(prefix="/money-engine", tags=["Global Money Engine"])
    calc = DailyProfitCalculator()
    gmap = GlobalMoneyMapEngine()
    bm_db = GlobalBenchmarkDatabase()
    opps = OpportunityDatabase()
    arch = BusinessAutomationArchitect()
    dash = FinancialLedgerDashboard()

    @router.get("/ladder")
    def get_ladder(
        selling_price_inr: float = Query(default=15_000.0, gt=0),
        variable_cost_inr: float = Query(default=2_500.0, ge=0),
        monthly_fixed_inr: float = Query(default=10_000.0, ge=0),
        cac_inr: float = Query(default=1_500.0, ge=0),
        tax_mode: str = Query(default="NEW_REGIME"),
    ) -> dict[str, Any]:
        try:
            plans = calc.solve_all_11_levels(
                offer_name="Configured Offer",
                selling_price_inr=selling_price_inr,
                variable_cost_per_unit_inr=variable_cost_inr,
                monthly_fixed_expenses_inr=monthly_fixed_inr,
                cac_inr=cac_inr,
                tax_mode=tax_mode,
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return {
            "levels_count": len(PROFIT_LADDER_LEVELS),
            "ladder": [lvl.to_dict() for lvl in PROFIT_LADDER_LEVELS],
            "solved_plans": [p.to_dict() for p in plans],
        }

    @router.post("/unit-economics")
    def compute_unit_econ(req: UnitEconomicsRequest) -> dict[str, Any]:
        try:
            inp = UnitEconomicsInput(**req.model_dump())
            scenarios = calc.run_scenarios(inp)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return {k.value: v.to_dict() for k, v in scenarios.items()}

    @router.get("/universes")
    def list_universes() -> dict[str, Any]:
        return {
            "mechanisms": [m.to_dict() for m in gmap.list_mechanisms()],
            "geographies": [g.to_dict() for g in gmap.list_geographies()],
            "global_countries": gmap.list_global_country_comparisons(),
        }

    @router.get("/benchmarks")
    def list_benchmarks(
        country: str | None = Query(default=None),
        city: str | None = Query(default=None),
        query: str | None = Query(default=None),
    ) -> dict[str, Any]:
        rows = bm_db.query_benchmarks(country=country, city=city, query=query)
        return {"total": len(rows), "summary": bm_db.summary(), "records": [r.to_dict() for r in rows]}

    @router.get("/opportunities")
    def list_opportunities(lens: str | None = Query(default=None)) -> dict[str, Any]:
        if lens:
            try:
                rows = opps.filter_by_lens(lens)
            except ValueError as exc:
                raise HTTPException(status_code=400, detail=str(exc)) from exc
        else:
            rows = opps.rank_opportunities()
        return {
            "total": len(rows),
            "filter_lenses": list(OPPORTUNITY_FILTER_LENSES),
            "opportunities": [o.to_dict() for o in rows],
            "rejected_ideas": [r.to_dict() for r in opps.list_rejected_ideas()],
        }

    @router.get("/workflows")
    def list_workflows() -> dict[str, Any]:
        wfs = arch.list_workflows()
        return {
            "total": len(wfs),
            "workflows": [w.to_dict() for w in wfs],
            "antigravity_automation_pack": arch.compile_antigravity_automation_pack(),
        }

    @router.post("/workflows/{workflow_id}/run")
    def run_workflow_endpoint(workflow_id: str) -> dict[str, Any]:
        ctx = TenantContext(tenant_id="default", actor_id="api", role=Role.OPERATOR)
        try:
            return arch.execute_workflow(ctx=ctx, workflow_id=workflow_id)
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc

    @router.get("/dashboard")
    def get_dashboard() -> dict[str, Any]:
        return dash.compute_dashboard_metrics()

    @router.post("/ledger")
    def add_ledger_entry(req: LedgerRecordRequest) -> dict[str, Any]:
        row_id = dash.record_entry(LedgerEntryInput(**req.model_dump()))
        return {"entry_id": row_id, "dashboard": dash.compute_dashboard_metrics()}

    @router.post("/build-everything")
    def build_everything(req: BuildEverythingRequest) -> dict[str, Any]:
        return GlobalMoneyDeliverablesBuilder().build_everything(
            docs_dir=req.docs_dir,
            dist_dir=req.dist_dir,
            export_prompts=req.export_prompts,
        )

    @router.get("/prompt")
    def get_master_prompt(
        fmt: str = Query(default="markdown"),
        include_body: bool = Query(default=False),
        include_apex_codex: bool = Query(default=False),
    ) -> dict[str, Any]:
        res = compile_global_money_master_prompt(fmt=fmt, include_apex_codex=include_apex_codex)
        if not include_body:
            return {k: v for k, v in res.items() if k != "content"}
        return res

    return router


def render_money_engine_html_response() -> HTMLResponse:
    """Serve interactive HTML CFO Financial Cockpit."""
    return HTMLResponse(content=FinancialLedgerDashboard().render_cockpit_html())
