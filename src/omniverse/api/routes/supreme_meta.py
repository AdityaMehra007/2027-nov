"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V15B Supreme Meta OS."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.supreme_meta_v15b.engine import (
    SupremeMetaV15BEngine,
    render_supreme_meta_html,
)
from omniverse.supreme_meta_v15b.prompt_compiler import (
    compile_portable_v15b_prompt,
    compile_v15b_supreme_meta_prompt,
)


class SupremeMetaDoEverythingRequest(BaseModel):
    target_daily_inr: float = 5_000.0
    hitl_approved: bool = False
    output_dir: str | None = None


class SupremeMetaBuildRequest(BaseModel):
    output_dir: str = "supreme_meta_v15b_suite"


def get_supreme_meta_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/supreme-meta/* endpoints."""
    router = APIRouter(
        prefix="/supreme-meta",
        tags=["Project Omega V15B Supreme Meta Prompt & Do-Everything OS"],
    )
    eng = SupremeMetaV15BEngine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.post("/do-everything")
    def do_everything(req: SupremeMetaDoEverythingRequest) -> dict[str, Any]:
        return eng.do_everything(
            target_daily_inr=req.target_daily_inr,
            hitl_approved=req.hitl_approved,
            output_dir=req.output_dir,
        )

    @router.get("/portable-prompt")
    def get_portable_prompt(include_body: bool = Query(default=False)) -> dict[str, Any]:
        res = compile_portable_v15b_prompt(repo_root=eng.repo_root)
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            res = compile_v15b_supreme_meta_prompt(fmt=fmt, repo_root=eng.repo_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/build-everything")
    def build_everything(req: SupremeMetaBuildRequest) -> dict[str, Any]:
        return eng.build_everything(output_dir=req.output_dir)

    return router


def render_supreme_meta_html_response() -> HTMLResponse:
    """Serve interactive V15B Supreme Meta Prompt & Do-Everything War Room HTML."""
    return HTMLResponse(content=render_supreme_meta_html())
