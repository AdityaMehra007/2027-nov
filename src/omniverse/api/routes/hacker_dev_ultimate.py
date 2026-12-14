"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V17B Hacker, Developer & Everything OS."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from omniverse.hacker_dev_ultimate.corpus import scan_hacker_dev_corpus
from omniverse.hacker_dev_ultimate.engine import (
    HackerDevUltimateV17BEngine,
    render_hacker_dev_v17b_html,
)
from omniverse.hacker_dev_ultimate.prompt_compiler import (
    compile_portable_v17b_prompt,
    compile_v17b_hacker_dev_prompt,
)


class HackerDevEthicalRequest(BaseModel):
    intent: str = Field(..., min_length=1)


class HackerDevDoEverythingRequest(BaseModel):
    target_daily_inr: float = Field(default=100_000.0, gt=0.0)
    hitl_approved: bool = False


class HackerDevBuildRequest(BaseModel):
    output_dir: str = "hacker_dev_v17b_suite"
    include_prompts: bool = True


def get_hacker_dev_ultimate_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/hacker-dev/* endpoints."""
    router = APIRouter(
        prefix="/hacker-dev",
        tags=["Project Omega V17B Supreme Hacker, Developer & Everything OS"],
    )
    eng = HackerDevUltimateV17BEngine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.get("/corpus")
    def get_corpus() -> dict[str, Any]:
        return scan_hacker_dev_corpus(repo_root=eng.repo_root)

    @router.post("/ethical-guard")
    def check_ethical_guard(req: HackerDevEthicalRequest) -> dict[str, Any]:
        return eng.evaluate_ethical_guard(req.intent)

    @router.get("/portable-prompt")
    def get_portable_prompt(include_body: bool = Query(default=False)) -> dict[str, Any]:
        res = compile_portable_v17b_prompt(repo_root=eng.repo_root)
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            res = compile_v17b_hacker_dev_prompt(fmt=fmt, repo_root=eng.repo_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/do-everything")
    def run_do_everything(req: HackerDevDoEverythingRequest) -> dict[str, Any]:
        return eng.do_everything(
            target_daily_inr=req.target_daily_inr,
            hitl_approved=req.hitl_approved,
        )

    @router.post("/build-everything")
    def run_build_everything(req: HackerDevBuildRequest) -> dict[str, Any]:
        return eng.build_everything(
            output_dir=req.output_dir,
            include_prompts=req.include_prompts,
        )

    return router


def render_hacker_dev_v17b_html_response() -> HTMLResponse:
    """Serve interactive V17B Hacker, Developer & Everything War Room HTML."""
    return HTMLResponse(content=render_hacker_dev_v17b_html())
