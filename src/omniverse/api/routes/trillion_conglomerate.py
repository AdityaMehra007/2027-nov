"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V12B Trillion Conglomerate OS."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.trillion_conglomerate.engine import (
    TrillionConglomerateEngine,
    render_trillion_conglomerate_html,
)
from omniverse.trillion_conglomerate.prompt_compiler import (
    compile_standalone_portable_conglomerate_prompt,
    compile_v12b_trillion_prompt,
)


class CostSellingRequest(BaseModel):
    unit_cost_price_usd: float = 350.0
    unit_selling_price_usd: float = 1800.0
    monthly_units: int = 250
    currency: str = "USD"
    gst_lut_export: bool = True


class TrillionBuildRequest(BaseModel):
    output_dir: str = "trillion_conglomerate_suite"


def get_trillion_conglomerate_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/trillion-conglomerate/* endpoints."""
    router = APIRouter(prefix="/trillion-conglomerate", tags=["Project Omega V12B Trillion Conglomerate & Markets OS"])
    eng = TrillionConglomerateEngine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.post("/economics")
    def compute_economics(req: CostSellingRequest) -> dict[str, Any]:
        try:
            return eng.compute_cost_to_price_unit_economics(
                unit_cost_price_usd=req.unit_cost_price_usd,
                unit_selling_price_usd=req.unit_selling_price_usd,
                monthly_units=req.monthly_units,
                currency=req.currency,
                gst_lut_export=req.gst_lut_export,
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @router.get("/run-all")
    def run_all(hitl_approved: bool = Query(default=False)) -> dict[str, Any]:
        return eng.run_conglomerate_os(hitl_approved=hitl_approved)

    @router.get("/portable-prompt")
    def get_portable_prompt(include_body: bool = Query(default=False)) -> dict[str, Any]:
        res = compile_standalone_portable_conglomerate_prompt(repo_root=eng.repo_root)
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            res = compile_v12b_trillion_prompt(fmt=fmt, repo_root=eng.repo_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/build-everything")
    def build_everything(req: TrillionBuildRequest) -> dict[str, Any]:
        return eng.build_everything(output_dir=req.output_dir)

    return router


def render_trillion_conglomerate_html_response() -> HTMLResponse:
    """Serve interactive V12B Trillion Conglomerate, Global Paperwork, Research & Markets War Room HTML."""
    return HTMLResponse(content=render_trillion_conglomerate_html())
