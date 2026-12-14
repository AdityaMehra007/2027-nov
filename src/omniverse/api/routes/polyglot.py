"""FastAPI routes & Interactive War Room HTML for OMEGA POLYGLOT OS."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.polyglot.polyglot_engine import (
    PolyglotBuildEngine,
    render_polyglot_html,
)


class PolyglotBuildRequest(BaseModel):
    output_dir: str = "polyglot_suite"
    bin_dir: str = "dist/polyglot/bin"
    include_heavy_monorepo_checks: bool = True


def get_polyglot_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/polyglot/* endpoints."""
    router = APIRouter(prefix="/polyglot", tags=["Omega Polyglot All-Languages OS"])
    eng = PolyglotBuildEngine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.get("/execute")
    def execute_all(
        settled_inr: int = Query(default=75_000, ge=0),
        new_settled_inr: int = Query(default=25_000, ge=0),
        pipeline_inr: int = Query(default=280_000, ge=0),
        payout_usd: int = Query(default=12_000, ge=0),
        threshold_usd: int = Query(default=2_500, ge=1),
        hitl_approved: bool = Query(default=False),
    ) -> dict[str, Any]:
        return eng.execute_all_languages(
            settled_inr=settled_inr,
            new_settled_inr=new_settled_inr,
            pipeline_inr=pipeline_inr,
            payout_usd=payout_usd,
            threshold_usd=threshold_usd,
            hitl_approved=hitl_approved,
        )

    @router.post("/build-everything")
    def build_everything(req: PolyglotBuildRequest) -> dict[str, Any]:
        return eng.build_everything(
            output_dir=req.output_dir,
            bin_dir=req.bin_dir,
            include_heavy_monorepo_checks=req.include_heavy_monorepo_checks,
        )

    return router


def render_polyglot_html_response() -> HTMLResponse:
    """Serve interactive OMEGA POLYGLOT OS War Room HTML."""
    return HTMLResponse(content=render_polyglot_html())
