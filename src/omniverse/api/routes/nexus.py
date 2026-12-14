"""FastAPI routes & Interactive Switchboard for OMNIVERSE Sovereign Nexus (/nexus)."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.build_everything import BuildEverythingOrchestrator
from omniverse.nexus_hub import NexusControlHubEngine, render_nexus_html


class NexusBuildRequest(BaseModel):
    output_dir: str = "dist/omniverse_unified_hub"


class MasterBuildRequest(BaseModel):
    output_dir: str = "dist/build_everything_master"
    report_path: str = "docs/artifacts/BUILD_EVERYTHING_REPORT.md"
    suite_root: str | None = None
    include_prompts: bool = True
    include_heavy: bool = False
    include_toolchains: bool = False


def get_nexus_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/nexus/* endpoints."""
    router = APIRouter(prefix="/nexus", tags=["Omniverse Sovereign Nexus"])
    hub = NexusControlHubEngine()
    master_builder = BuildEverythingOrchestrator()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return hub.get_overview()

    @router.get("/prompts")
    def list_prompts() -> dict[str, Any]:
        items = hub.discover_prompts()
        return {"total": len(items), "prompts": items}

    @router.get("/prompts/{filename:path}")
    def get_prompt(filename: str, include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            return hub.read_prompt_pack(filename, include_body=include_body)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc

    @router.post("/build-everything")
    def build_everything(req: NexusBuildRequest) -> dict[str, Any]:
        return hub.build_everything(output_dir=req.output_dir)

    @router.post("/build-all")
    def build_all_layers(req: MasterBuildRequest) -> dict[str, Any]:
        return master_builder.build_everything(
            output_dir=req.output_dir,
            report_path=req.report_path,
            suite_root=req.suite_root,
            include_prompts=req.include_prompts,
            include_heavy=req.include_heavy,
            include_toolchains=req.include_toolchains,
        )

    return router


def render_nexus_html_response() -> HTMLResponse:
    """Serve interactive Sovereign Nexus switchboard HTML."""
    return HTMLResponse(content=render_nexus_html())
