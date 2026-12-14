"""FastAPI routes & Console HTML for PROJECT OMEGA ∞ (V3,000,000,000.0)."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.omega_infinity.builder import (
    OmegaInfinityEngine,
    render_omega_infinity_html,
)
from omniverse.omega_infinity.career_universities import (
    GLOBAL_CAREER_UNIVERSE_100,
    audit_bba_university_eligibility,
)
from omniverse.omega_infinity.engines import WealthArchitectureEngine
from omniverse.omega_infinity.prompt_compiler import compile_omega_infinity_prompt
from omniverse.omega_infinity.truth_profile import (
    build_personal_truth_database,
    run_reality_audit,
)


class OmegaInfinityBuildRequest(BaseModel):
    output_dir: str = "omega_infinity_suite"


def get_omega_infinity_router() -> APIRouter:
    """Build FastAPI router exposing Personal Truth Audit, 100 Careers, Eligibility, 30Y Wealth & V3B Prompt."""
    router = APIRouter(prefix="/omega-infinity", tags=["Project Omega Infinity V3B"])

    @router.get("/truth-audit")
    def get_truth_audit() -> dict[str, Any]:
        truth = build_personal_truth_database()
        return {"truth_profile": truth, "reality_audit": run_reality_audit(truth)}

    @router.get("/careers")
    def list_careers(limit: int = Query(default=100, ge=1, le=100)) -> dict[str, Any]:
        items = [c.to_dict() for c in GLOBAL_CAREER_UNIVERSE_100[:limit]]
        return {"total": len(GLOBAL_CAREER_UNIVERSE_100), "returned": len(items), "careers": items}

    @router.get("/universities/eligibility")
    def get_eligibility(cgpa: float = Query(default=6.33)) -> dict[str, Any]:
        rows = audit_bba_university_eligibility(cgpa=cgpa)
        return {"total": len(rows), "programs": rows}

    @router.get("/wealth/simulate")
    def simulate_wealth(
        monthly_income_inr: float = Query(default=90_000.0, ge=0),
        monthly_expense_inr: float = Query(default=42_000.0, ge=0),
    ) -> dict[str, Any]:
        return WealthArchitectureEngine().simulate_horizons(
            monthly_income_inr=monthly_income_inr,
            monthly_expense_inr=monthly_expense_inr,
        )

    @router.post("/build-everything")
    def build_everything(req: OmegaInfinityBuildRequest) -> dict[str, Any]:
        return OmegaInfinityEngine().build_everything(output_dir=req.output_dir)

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        res = compile_omega_infinity_prompt(fmt=fmt)
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    return router


def render_omega_infinity_html_response() -> HTMLResponse:
    """Serve PROJECT OMEGA ∞ intelligence console HTML."""
    return HTMLResponse(content=render_omega_infinity_html())
