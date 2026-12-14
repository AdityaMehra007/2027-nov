"""FastAPI routes & cockpit UI for PROJECT OMEGA V4B Hacker, Developer & Open-Source Codex."""

from __future__ import annotations

from dataclasses import asdict
from typing import Any

from fastapi import APIRouter, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.hacker_codex.builder import (
    HackerDevBuildEverythingEngine,
    render_hacker_codex_html,
)
from omniverse.hacker_codex.inventory import (
    DEV_PROTOTYPES_4,
    HACKER_DEV_ARCHETYPES_12,
    SCRATCH_BUILD_SYSTEMS_16,
    HackerDevUniverseInventory,
)
from omniverse.hacker_codex.prompt_compiler import compile_v4b_hacker_dev_prompt


class HackerCodexBuildRequest(BaseModel):
    output_dir: str = "hacker_codex_suite"


def get_hacker_codex_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/hacker-codex/* endpoints."""
    router = APIRouter(prefix="/hacker-codex", tags=["Project Omega V4B Hacker Codex"])

    @router.get("/inventory")
    def get_inventory(sample_query: str = Query(default="compiler")) -> dict[str, Any]:
        return HackerDevUniverseInventory().collect_snapshot(sample_query=sample_query)

    @router.get("/blueprints")
    def get_blueprints() -> dict[str, Any]:
        return {
            "scratch_builds": [asdict(b) for b in SCRATCH_BUILD_SYSTEMS_16],
            "dev_archetypes": [asdict(a) for a in HACKER_DEV_ARCHETYPES_12],
            "prototypes": sorted(DEV_PROTOTYPES_4.keys()),
        }

    @router.post("/build-everything")
    def build_everything(req: HackerCodexBuildRequest) -> dict[str, Any]:
        return HackerDevBuildEverythingEngine().build_everything(output_dir=req.output_dir)

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        res = compile_v4b_hacker_dev_prompt(fmt=fmt)
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    return router


def render_hacker_codex_html_response() -> HTMLResponse:
    """Serve interactive V4B Hacker & Developer Codex cockpit."""
    return HTMLResponse(content=render_hacker_codex_html())
