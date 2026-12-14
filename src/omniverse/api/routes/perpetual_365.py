"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V16B 24/7/365 Perpetual Multi-Layer OS."""

from __future__ import annotations

import tempfile
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from omniverse.perpetual_365.engine import (
    Perpetual365Engine,
    render_perpetual_365_html,
)
from omniverse.perpetual_365.prompt_compiler import (
    compile_portable_v16b_perpetual_prompt,
    compile_v16b_perpetual_prompt,
)


class PerpetualSimRequest(BaseModel):
    days: int = Field(default=365, ge=1, le=3650)
    hitl_approved: bool = False


class PerpetualBuildRequest(BaseModel):
    output_dir: str = "perpetual_365_suite"


def get_perpetual_365_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/perpetual-ops/* endpoints."""
    router = APIRouter(
        prefix="/perpetual-ops",
        tags=["Project Omega V16B 24/7/365 Perpetual Multi-Layer Operations OS"],
    )
    eng = Perpetual365Engine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.get("/tick")
    def run_tick(
        hitl_approved: bool = Query(default=False),
        force_fault_test: bool = Query(default=True),
    ) -> dict[str, Any]:
        with tempfile.TemporaryDirectory() as tmp:
            return eng.run_tick(
                db_path=Path(tmp) / "api_tick.db",
                hitl_approved=hitl_approved,
                force_fault_test=force_fault_test,
            )

    @router.post("/simulate-365")
    def simulate_365(req: PerpetualSimRequest) -> dict[str, Any]:
        with tempfile.TemporaryDirectory() as tmp:
            return eng.simulate_365_day_endurance(
                db_path=Path(tmp) / "api_sim365.db",
                days=req.days,
                hitl_approved=req.hitl_approved,
            )

    @router.get("/portable-prompt")
    def get_portable_prompt(include_body: bool = Query(default=False)) -> dict[str, Any]:
        res = compile_portable_v16b_perpetual_prompt(repo_root=eng.repo_root)
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            res = compile_v16b_perpetual_prompt(fmt=fmt, repo_root=eng.repo_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/build-everything")
    def build_everything(req: PerpetualBuildRequest) -> dict[str, Any]:
        return eng.build_everything(output_dir=req.output_dir)

    return router


def render_perpetual_365_html_response() -> HTMLResponse:
    """Serve interactive V16B 24/7/365 Perpetual Multi-Layer War Room HTML."""
    return HTMLResponse(content=render_perpetual_365_html())
