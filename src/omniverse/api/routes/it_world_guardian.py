"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V11B IT World Guardian OS."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.it_world_guardian.engine import (
    ITWorldGuardianEngine,
    render_it_world_guardian_html,
)
from omniverse.it_world_guardian.prompt_compiler import (
    compile_standalone_portable_guardian_prompt,
    compile_v11b_world_guardian_prompt,
)


class EthicsCheckRequest(BaseModel):
    action_intent: str


class GuardianBuildRequest(BaseModel):
    output_dir: str = "it_world_guardian_suite"


def get_it_world_guardian_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/it-guardian/* endpoints."""
    router = APIRouter(prefix="/it-guardian", tags=["Project Omega V11B Hacker, IT Industry & World Guardian OS"])
    eng = ITWorldGuardianEngine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.get("/missions")
    def run_missions(hitl_approved: bool = Query(default=False)) -> dict[str, Any]:
        return eng.run_world_improvement_missions(hitl_approved=hitl_approved)

    @router.post("/ethics-check")
    def check_ethics(req: EthicsCheckRequest) -> dict[str, Any]:
        return eng.evaluate_ethical_guard(req.action_intent)

    @router.get("/portable-prompt")
    def get_portable_prompt(include_body: bool = Query(default=False)) -> dict[str, Any]:
        res = compile_standalone_portable_guardian_prompt(repo_root=eng.repo_root)
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            res = compile_v11b_world_guardian_prompt(fmt=fmt, repo_root=eng.repo_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/build-everything")
    def build_everything(req: GuardianBuildRequest) -> dict[str, Any]:
        return eng.build_everything(output_dir=req.output_dir)

    return router


def render_it_world_guardian_html_response() -> HTMLResponse:
    """Serve interactive V11B Hacker, IT Industry & World Guardian War Room HTML."""
    return HTMLResponse(content=render_it_world_guardian_html())
