"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V14B Daily Treasury OS."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.daily_treasury_outcomes.engine import (
    DailyTreasuryOutcomesEngine,
    render_daily_treasury_html,
)
from omniverse.daily_treasury_outcomes.prompt_compiler import (
    compile_standalone_portable_incomes_outcomes_prompt,
    compile_v14b_daily_treasury_prompt,
)


class DailyTreasuryBuildRequest(BaseModel):
    output_dir: str = "daily_treasury_suite"


def get_daily_treasury_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/daily-treasury/* endpoints."""
    router = APIRouter(
        prefix="/daily-treasury",
        tags=["Project Omega V14B Global Incomes, Outcomes & Daily Treasury OS"],
    )
    eng = DailyTreasuryOutcomesEngine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.get("/daily-plan")
    def get_daily_plan(
        target_daily_inr: float = Query(default=5_000.0, gt=0.0),
        hitl_approved: bool = Query(default=False),
    ) -> dict[str, Any]:
        return eng.build_daily_money_execution_plan(
            target_daily_inr=target_daily_inr,
            hitl_approved=hitl_approved,
        )

    @router.get("/cycle")
    def run_cycle(
        target_daily_inr: float = Query(default=5_000.0, gt=0.0),
        hitl_approved: bool = Query(default=False),
    ) -> dict[str, Any]:
        return eng.run_daily_operating_cycle(
            target_daily_inr=target_daily_inr,
            hitl_approved=hitl_approved,
        )

    @router.get("/portable-prompt")
    def get_portable_prompt(include_body: bool = Query(default=False)) -> dict[str, Any]:
        res = compile_standalone_portable_incomes_outcomes_prompt(repo_root=eng.repo_root)
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            res = compile_v14b_daily_treasury_prompt(fmt=fmt, repo_root=eng.repo_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/build-everything")
    def build_everything(req: DailyTreasuryBuildRequest) -> dict[str, Any]:
        return eng.build_everything(output_dir=req.output_dir)

    return router


def render_daily_treasury_html_response() -> HTMLResponse:
    """Serve interactive V14B Global Incomes, Outcomes & Daily Treasury War Room HTML."""
    return HTMLResponse(content=render_daily_treasury_html())
