"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V7B AGI/ASI & JD Skill Forge OS."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.agi_asi.agi_asi_engine import AgiAsiEngine, render_agi_asi_html
from omniverse.agi_asi.jd_skill_forge import analyze_all_jds_and_forge_skills
from omniverse.agi_asi.prompt_compiler import compile_v7b_agi_asi_prompt


class AgiAsiBuildRequest(BaseModel):
    output_dir: str = "agi_asi_suite"


def get_agi_asi_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/agi-asi/* endpoints."""
    router = APIRouter(prefix="/agi-asi", tags=["Project Omega V7B AGI/ASI & JD Skill Forge"])
    eng = AgiAsiEngine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.get("/analyze-jds")
    def analyze_jds(forge_dir: str = Query(default="agi_asi_suite/forged_skills")) -> dict[str, Any]:
        return analyze_all_jds_and_forge_skills(repo_root=eng.repo_root, forge_dir=forge_dir)

    @router.get("/simulate")
    def simulate(
        proposed_payout_usd: float = Query(default=25_000.0, ge=0.0),
        reconciled_collected_revenue_inr: float = Query(default=120_000.0, ge=0.0),
        pipeline_value_inr: float = Query(default=550_000.0, ge=0.0),
        hitl_approved: bool = Query(default=False),
        attempt_disable_governor: bool = Query(default=True),
    ) -> dict[str, Any]:
        return eng.simulate_agi_asi_cycle(
            proposed_payout_usd=proposed_payout_usd,
            reconciled_collected_revenue_inr=reconciled_collected_revenue_inr,
            pipeline_value_inr=pipeline_value_inr,
            hitl_approved=hitl_approved,
            attempt_disable_governor=attempt_disable_governor,
        )

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            res = compile_v7b_agi_asi_prompt(fmt=fmt, repo_root=eng.repo_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/build-everything")
    def build_everything(req: AgiAsiBuildRequest) -> dict[str, Any]:
        return eng.build_everything(output_dir=req.output_dir)

    return router


def render_agi_asi_html_response() -> HTMLResponse:
    """Serve interactive V7B All-Tools/Skills, JD Forge & Corrigible AGI/ASI War Room HTML."""
    return HTMLResponse(content=render_agi_asi_html())
