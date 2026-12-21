"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V19B Global Tech Empire OS."""

from __future__ import annotations

import tempfile
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from omniverse.tech_empire_v19b.engine import (
    TechEmpireV19BEngine,
    render_tech_empire_v19b_html,
)
from omniverse.tech_empire_v19b.prompt_compiler import (
    compile_portable_v19b_tech_empire_prompt,
    compile_v19b_tech_empire_prompt,
)


class EmpireSimulationRequest(BaseModel):
    company_mode: str = "HYBRID_EMPIRE"
    target_scale: str = "HYPERSCALE"
    budget_usd: float = Field(default=10_000_000.0, gt=0.0)
    hitl_approved: bool = False


class TechEmpireBuildRequest(BaseModel):
    output_dir: str = "tech_empire_v19b_suite"


def get_tech_empire_v19b_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/tech-empire/* endpoints."""
    router = APIRouter(
        prefix="/tech-empire",
        tags=["Project Omega V19B Global Tech Empire, GCC, MNC & Startup OS"],
    )
    eng = TechEmpireV19BEngine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.get("/architect")
    def architect(
        company_mode: str = Query(default="HYBRID_EMPIRE"),
        target_scale: str = Query(default="HYPERSCALE"),
        budget_usd: float = Query(default=10_000_000.0, gt=0.0),
        hitl_approved: bool = Query(default=False),
    ) -> dict[str, Any]:
        try:
            return eng.architect_company_blueprint(
                company_mode=company_mode,
                target_scale=target_scale,
                budget_usd=budget_usd,
                hitl_approved=hitl_approved,
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @router.post("/simulate")
    def simulate(req: EmpireSimulationRequest) -> dict[str, Any]:
        try:
            with tempfile.TemporaryDirectory() as tmp:
                return eng.run_empire_simulation(
                    company_mode=req.company_mode,
                    target_scale=req.target_scale,
                    budget_usd=req.budget_usd,
                    db_path=Path(tmp) / "api_sim.db",
                    hitl_approved=req.hitl_approved,
                )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @router.get("/portable-prompt")
    def get_portable_prompt(include_body: bool = Query(default=False)) -> dict[str, Any]:
        res = compile_portable_v19b_tech_empire_prompt(repo_root=eng.repo_root)
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            res = compile_v19b_tech_empire_prompt(fmt=fmt, repo_root=eng.repo_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/build-everything")
    def build_everything(req: TechEmpireBuildRequest) -> dict[str, Any]:
        return eng.build_everything(output_dir=req.output_dir)

    return router


def render_tech_empire_v19b_html_response() -> HTMLResponse:
    """Serve interactive V19B Global Tech Empire, GCC, MNC & Startup War Room HTML."""
    return HTMLResponse(content=render_tech_empire_v19b_html())
