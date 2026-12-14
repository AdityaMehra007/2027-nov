"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V9B Top-100 Universities Business OS."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.university_business.prompt_compiler import (
    compile_v9b_university_business_prompt,
)
from omniverse.university_business.runnable_kernels import (
    UniversityBusinessEngine,
    render_university_business_html,
)


class UniversityBusinessBuildRequest(BaseModel):
    output_dir: str = "university_business_suite"


def get_university_business_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/university-projects/* endpoints."""
    router = APIRouter(prefix="/university-projects", tags=["Project Omega V9B Top-100 Universities Business OS"])
    eng = UniversityBusinessEngine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.get("/run-flagships")
    def run_flagships(hitl_approved: bool = Query(default=False)) -> dict[str, Any]:
        return eng.run_flagship_university_kernels(hitl_approved=hitl_approved)

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            res = compile_v9b_university_business_prompt(fmt=fmt, repo_root=eng.repo_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/build-everything")
    def build_everything(req: UniversityBusinessBuildRequest) -> dict[str, Any]:
        return eng.build_everything(output_dir=req.output_dir)

    return router


def render_university_business_html_response() -> HTMLResponse:
    """Serve interactive V9B Harvard, MIT, Stanford & Top-100 Universities Business War Room HTML."""
    return HTMLResponse(content=render_university_business_html())
