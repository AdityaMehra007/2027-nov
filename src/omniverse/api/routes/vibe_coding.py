"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V10B Supreme Vibe Coding OS."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.vibe_coding.engine import VibeCodingEngine, render_vibe_coding_html
from omniverse.vibe_coding.prompt_compiler import (
    compile_standalone_portable_vibe_prompt,
    compile_v10b_vibe_coding_prompt,
)


class VibeCompileRequest(BaseModel):
    intent: str
    stack: str = "fullstack_fastapi_ts"
    hitl_approved: bool = False


class VibeAuditRequest(BaseModel):
    code: str


class VibeBuildRequest(BaseModel):
    output_dir: str = "vibe_coding_suite"


def get_vibe_coding_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/vibe-coding/* endpoints."""
    router = APIRouter(prefix="/vibe-coding", tags=["Project Omega V10B Supreme Vibe Coding OS"])
    eng = VibeCodingEngine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.post("/compile")
    def compile_blueprint(req: VibeCompileRequest) -> dict[str, Any]:
        return eng.compile_vibe_blueprint(intent=req.intent, stack=req.stack, hitl_approved=req.hitl_approved)

    @router.post("/audit")
    def audit_code(req: VibeAuditRequest) -> dict[str, Any]:
        return eng.audit_vibe_code(req.code)

    @router.get("/portable-prompt")
    def get_portable_prompt(include_body: bool = Query(default=False)) -> dict[str, Any]:
        res = compile_standalone_portable_vibe_prompt(repo_root=eng.repo_root)
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            res = compile_v10b_vibe_coding_prompt(fmt=fmt, repo_root=eng.repo_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/build-everything")
    def build_everything(req: VibeBuildRequest) -> dict[str, Any]:
        return eng.build_everything(output_dir=req.output_dir)

    return router


def render_vibe_coding_html_response() -> HTMLResponse:
    """Serve interactive V10B Supreme Vibe Coding OS & Prompt Forge War Room HTML."""
    return HTMLResponse(content=render_vibe_coding_html())
