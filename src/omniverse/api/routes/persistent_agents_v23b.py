"""FastAPI routes & War Room HTML for V23B Patterns for Building Persistent Agents OS."""

from __future__ import annotations

import datetime as dt
import tempfile
from pathlib import Path

from fastapi import APIRouter
from fastapi.responses import HTMLResponse

from omniverse.persistent_agents_v23b import (
    PersistentAgentsV23BEngine,
    list_persistent_agents_universe,
    render_persistent_agents_html,
)


def render_persistent_agents_html_response() -> HTMLResponse:
    return HTMLResponse(content=render_persistent_agents_html())


def get_persistent_agents_v23b_router() -> APIRouter:
    router = APIRouter(prefix="/persistent-agents", tags=["Persistent Agents V23B"])

    @router.get("/overview")
    def overview() -> dict:
        return PersistentAgentsV23BEngine().get_overview()

    @router.get("/patterns")
    def patterns() -> dict:
        return list_persistent_agents_universe()

    @router.post("/simulate-crash-resume")
    def simulate_crash_resume() -> dict:
        with tempfile.TemporaryDirectory() as tmp:
            return PersistentAgentsV23BEngine().simulate_crash_and_resume(
                db_path=Path(tmp) / "pa_sim.db",
                run_id=f"pa-api-{dt.datetime.now(dt.UTC).strftime('%Y%m%d%H%M%S%f')}",
            )

    @router.post("/build-everything")
    def build_everything() -> dict:
        return PersistentAgentsV23BEngine().build_everything()

    return router
