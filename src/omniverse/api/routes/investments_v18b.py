"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V18B Global Investments OS."""

from __future__ import annotations

import tempfile
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from omniverse.investments_v18b.engine import (
    InvestmentsV18BEngine,
    render_investments_v18b_html,
)
from omniverse.investments_v18b.prompt_compiler import (
    compile_portable_v18b_investments_prompt,
    compile_v18b_investments_prompt,
)


class PaperRebalanceRequest(BaseModel):
    capital_inr: float = Field(default=1_000_000.0, gt=0.0)
    risk_profile: str = "BALANCED"
    hitl_approved: bool = False


class InvestmentsBuildRequest(BaseModel):
    output_dir: str = "investments_v18b_suite"


def get_investments_v18b_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/investments/* endpoints."""
    router = APIRouter(
        prefix="/investments",
        tags=["Project Omega V18B Global Investments & Fiduciary Capital OS"],
    )
    eng = InvestmentsV18BEngine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.get("/allocate")
    def allocate(
        investable_capital_inr: float = Query(default=1_000_000.0, gt=0.0),
        horizon_years: int = Query(default=10, ge=1, le=60),
        risk_profile: str = Query(default="BALANCED"),
        monthly_contribution_inr: float = Query(default=0.0, ge=0.0),
        hitl_approved: bool = Query(default=False),
    ) -> dict[str, Any]:
        try:
            return eng.analyze_asset_allocation(
                investable_capital_inr=investable_capital_inr,
                horizon_years=horizon_years,
                risk_profile=risk_profile,
                monthly_contribution_inr=monthly_contribution_inr,
                hitl_approved=hitl_approved,
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @router.post("/rebalance-paper")
    def rebalance_paper(req: PaperRebalanceRequest) -> dict[str, Any]:
        try:
            with tempfile.TemporaryDirectory() as tmp:
                return eng.execute_paper_portfolio_rebalance(
                    capital_inr=req.capital_inr,
                    risk_profile=req.risk_profile,
                    db_path=Path(tmp) / "api_reb.db",
                    hitl_approved=req.hitl_approved,
                )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @router.get("/portable-prompt")
    def get_portable_prompt(include_body: bool = Query(default=False)) -> dict[str, Any]:
        res = compile_portable_v18b_investments_prompt(repo_root=eng.repo_root)
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            res = compile_v18b_investments_prompt(fmt=fmt, repo_root=eng.repo_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/build-everything")
    def build_everything(req: InvestmentsBuildRequest) -> dict[str, Any]:
        return eng.build_everything(output_dir=req.output_dir)

    return router


def render_investments_v18b_html_response() -> HTMLResponse:
    """Serve interactive V18B Global Investments & Fiduciary Allocation War Room HTML."""
    return HTMLResponse(content=render_investments_v18b_html())
