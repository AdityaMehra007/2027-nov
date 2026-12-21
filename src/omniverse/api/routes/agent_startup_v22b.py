"""FastAPI routes & HTML War Room for V22B Agent-First Startup & Gemini Workforce OS."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse

from omniverse.agent_startup_v22b.engine import (
    AgentFirstStartupV22BEngine,
    render_agent_first_startup_html,
)
from omniverse.agent_startup_v22b.universe import list_agent_first_startup_universe


def render_agent_startup_html_response() -> HTMLResponse:
    return HTMLResponse(content=render_agent_first_startup_html())


def get_agent_startup_v22b_router() -> APIRouter:
    router = APIRouter(prefix="/agent-startup", tags=["Agent-First Startup V22B"])

    @router.get("/overview")
    def overview() -> dict:
        return AgentFirstStartupV22BEngine().get_overview()

    @router.get("/universe")
    def universe() -> dict:
        return list_agent_first_startup_universe()

    @router.get("/plan")
    def plan(
        startup_name: str = Query(default="Apex Agent Labs"),
        monthly_token_usd_budget: float = Query(default=500.0, gt=0.0),
        target_active_clients: int = Query(default=5, ge=0),
    ) -> dict:
        try:
            return AgentFirstStartupV22BEngine().plan_workforce(
                startup_name=startup_name,
                monthly_token_usd_budget=monthly_token_usd_budget,
                target_active_clients=target_active_clients,
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @router.post("/build-everything")
    def build_everything() -> dict:
        return AgentFirstStartupV22BEngine().build_everything()

    return router
