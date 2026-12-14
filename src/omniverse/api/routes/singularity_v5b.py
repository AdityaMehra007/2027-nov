"""FastAPI routes & War Room HTML for PROJECT OMEGA V5B Singularity Master Plan."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.singularity_v5b.planner import (
    SingularityV5BMasterPlanEngine,
    render_singularity_v5b_html,
)
from omniverse.singularity_v5b.prompt_compiler import compile_v5b_master_prompt


class SingularityV5BBuildRequest(BaseModel):
    output_dir: str = "singularity_v5b_suite"


def get_singularity_v5b_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/singularity-v5b/* endpoints."""
    router = APIRouter(prefix="/singularity-v5b", tags=["Project Omega V5B Singularity Plan"])

    @router.get("/plan")
    def get_plan() -> dict[str, Any]:
        return SingularityV5BMasterPlanEngine().generate_master_plan()

    @router.post("/build-everything")
    def build_everything(req: SingularityV5BBuildRequest) -> dict[str, Any]:
        return SingularityV5BMasterPlanEngine().build_everything(output_dir=req.output_dir)

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        res = compile_v5b_master_prompt(fmt=fmt)
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    return router


def render_singularity_v5b_html_response() -> HTMLResponse:
    """Serve interactive V5B Singularity War Room HTML page."""
    return HTMLResponse(content=render_singularity_v5b_html())
