"""FastAPI router & HTML Console for BBA Fortune 500 MNC & Startup Interview Portfolio Suite."""

from __future__ import annotations

from typing import Any, Dict, Optional

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from omniverse.bba_portfolio.analytics_builder import compute_all_project_analytics
from omniverse.bba_portfolio.builder import BBAPortfolioEngine
from omniverse.bba_portfolio.catalog import (
    APTITUDE_FORMULAS_25,
    BBA_12_PROJECTS,
    BEHAVIORAL_STAR_BANK_30,
    CASE_AND_GUESSTIMATE_BANK,
    GD_TOPIC_BRIEFS,
    MASTER_AI_PROMPTS_25,
    OUTREACH_TEMPLATES_10,
    PAST_PRESENT_FUTURE_MATRIX,
    TECHNICAL_QA_BANK,
    get_company_battle_brief,
    list_target_companies,
)
from omniverse.bba_portfolio.portfolio_site import render_bba_portfolio_console_html
from omniverse.bba_portfolio.prompt_compiler import compile_bba_master_prompt


class BBABuildRequest(BaseModel):
    output_dir: str = Field(default="bba_portfolio_suite", min_length=1, max_length=300)
    candidate_name: str = Field(default="Aditya Mehra", min_length=1, max_length=120)


def get_bba_portfolio_router() -> APIRouter:
    """Build FastAPI router exposing 12 BBA projects, 500+ companies, Past-Present-Future & V2B Prompt."""
    router = APIRouter(prefix="/bba", tags=["BBA Interview Portfolio OS"])
    engine = BBAPortfolioEngine()

    @router.get("/projects")
    def list_projects() -> Dict[str, Any]:
        return {
            "total": len(BBA_12_PROJECTS),
            "projects": [p.to_dict() for p in BBA_12_PROJECTS],
        }

    @router.get("/analytics")
    def get_analytics_summary() -> Dict[str, Any]:
        snap = compute_all_project_analytics()
        return {
            "PRJ-01": {
                "dcf": snap["PRJ-01"]["dcf"],
                "balance_sheet_checks": snap["PRJ-01"]["balance_sheet_checks"],
                "working_capital": snap["PRJ-01"]["working_capital"],
            },
            "PRJ-03": {k: v for k, v in snap["PRJ-03"].items() if k != "rows"},
            "PRJ-04": {k: v for k, v in snap["PRJ-04"].items() if k != "transactions"},
            "PRJ-05": {k: v for k, v in snap["PRJ-05"].items() if k != "journeys"},
            "PRJ-07": {k: v for k, v in snap["PRJ-07"].items() if k != "orders"},
            "PRJ-08": {k: v for k, v in snap["PRJ-08"].items() if k != "skus"},
            "PRJ-09": snap["PRJ-09"],
            "PRJ-10": snap["PRJ-10"],
            "PRJ-11": {k: v for k, v in snap["PRJ-11"].items() if k != "rows"},
            "PRJ-12": {k: v for k, v in snap["PRJ-12"].items() if k not in ("survey", "monthly_model")},
        }

    @router.get("/past-present-future")
    def past_present_future() -> Dict[str, Any]:
        return {
            "total_domains": len(PAST_PRESENT_FUTURE_MATRIX),
            "domains": [d.to_dict() for d in PAST_PRESENT_FUTURE_MATRIX],
        }

    @router.get("/companies")
    def list_companies(
        tier: Optional[str] = Query(default=None),
        query: Optional[str] = Query(default=None),
        limit: int = Query(default=100, ge=1, le=1000),
    ) -> Dict[str, Any]:
        items = list_target_companies(tier=tier, query=query, limit=limit)
        return {"total_returned": len(items), "companies": items}

    @router.get("/companies/battle-brief")
    def company_battle_brief(
        company: str = Query(..., min_length=1),
        role_title: Optional[str] = Query(default=None),
    ) -> Dict[str, Any]:
        return get_company_battle_brief(company, role_title=role_title)

    @router.get("/warfare")
    def warfare_bank() -> Dict[str, Any]:
        return {
            "aptitude_formulas_count": len(APTITUDE_FORMULAS_25),
            "gd_topics_count": len(GD_TOPIC_BRIEFS),
            "cases_guesstimates_count": len(CASE_AND_GUESSTIMATE_BANK),
            "technical_qa_count": len(TECHNICAL_QA_BANK),
            "behavioral_star_count": len(BEHAVIORAL_STAR_BANK_30),
            "outreach_templates_count": len(OUTREACH_TEMPLATES_10),
            "master_ai_prompts_count": len(MASTER_AI_PROMPTS_25),
            "sample_formulas": APTITUDE_FORMULAS_25[:10],
            "sample_cases": CASE_AND_GUESSTIMATE_BANK[:6],
            "master_ai_prompts": MASTER_AI_PROMPTS_25,
        }

    @router.get("/prompt")
    def bba_master_prompt(
        fmt: str = Query(default="markdown"),
        candidate_name: str = Query(default="Aditya Mehra"),
        include_body: bool = Query(default=False),
    ) -> Dict[str, Any]:
        try:
            res = compile_bba_master_prompt(fmt=fmt, candidate_name=candidate_name)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        if not include_body:
            res = {k: v for k, v in res.items() if k != "content"}
        return res

    @router.post("/build-everything")
    def build_everything(body: BBABuildRequest) -> Dict[str, Any]:
        return engine.build_everything(
            output_dir=body.output_dir,
            candidate_name=body.candidate_name,
        )

    return router


def render_bba_portfolio_html_response() -> HTMLResponse:
    return HTMLResponse(content=render_bba_portfolio_console_html())
