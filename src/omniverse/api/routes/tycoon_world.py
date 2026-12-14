"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V6B Tycoon World OS."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.tycoon_world.prompt_compiler import compile_v6b_tycoon_world_prompt
from omniverse.tycoon_world.tycoon_engine import (
    TycoonWorldEngine,
    render_tycoon_world_html,
)


class TycoonWorldBuildRequest(BaseModel):
    output_dir: str = "tycoon_world_suite"


def get_tycoon_world_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/tycoon-world/* endpoints."""
    router = APIRouter(prefix="/tycoon-world", tags=["Project Omega V6B Tycoon World"])
    eng = TycoonWorldEngine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.get("/simulate")
    def simulate(
        annual_job_ctc_inr: float = Query(default=1_200_000.0, ge=0.0),
        agency_retainer_clients: int = Query(default=3, ge=0),
        retainer_price_inr: float = Query(default=35_000.0, ge=0.0),
        monthly_fixed_opex_inr: float = Query(default=15_000.0, ge=0.0),
        reconciled_collected_revenue_inr: float = Query(default=75_000.0, ge=0.0),
        pipeline_value_inr: float = Query(default=280_000.0, ge=0.0),
        proposed_payout_usd: float = Query(default=12_000.0, ge=0.0),
        hitl_approved: bool = Query(default=False),
    ) -> dict[str, Any]:
        return eng.simulate_official_dual_track(
            annual_job_ctc_inr=annual_job_ctc_inr,
            agency_retainer_clients=agency_retainer_clients,
            retainer_price_inr=retainer_price_inr,
            monthly_fixed_opex_inr=monthly_fixed_opex_inr,
            reconciled_collected_revenue_inr=reconciled_collected_revenue_inr,
            pipeline_value_inr=pipeline_value_inr,
            proposed_payout_usd=proposed_payout_usd,
            hitl_approved=hitl_approved,
        )

    @router.get("/prompt")
    def get_prompt(
        fmt: str = Query(default="markdown"),
        include_body: bool = Query(default=False),
    ) -> dict[str, Any]:
        try:
            res = compile_v6b_tycoon_world_prompt(fmt=fmt)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/build-everything")
    def build_everything(req: TycoonWorldBuildRequest) -> dict[str, Any]:
        return eng.build_everything(output_dir=req.output_dir)

    return router


def render_tycoon_world_html_response() -> HTMLResponse:
    """Serve interactive V6B World, Job & Business Tycoon War Room HTML."""
    return HTMLResponse(content=render_tycoon_world_html())
