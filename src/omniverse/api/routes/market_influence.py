"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V8B Global Influence & Markets OS."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.global_market_influence.market_value_engine import (
    MarketValueEngine,
    render_market_influence_html,
)
from omniverse.global_market_influence.prompt_compiler import (
    compile_v8b_market_influence_prompt,
)


class MarketInfluenceBuildRequest(BaseModel):
    output_dir: str = "market_influence_suite"


def get_market_influence_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/market-influence/* endpoints."""
    router = APIRouter(prefix="/market-influence", tags=["Project Omega V8B Global Influence & Markets"])
    eng = MarketValueEngine()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.get("/price-offer")
    def price_offer(
        client_currency: str = Query(default="USD"),
        monthly_fee_foreign: float = Query(default=3_500.0, ge=0.0),
        setup_fee_foreign: float = Query(default=2_500.0, ge=0.0),
        india_delivery_cost_inr: float = Query(default=65_000.0, ge=0.0),
        gst_lut_export: bool = Query(default=True),
    ) -> dict[str, Any]:
        return eng.price_cross_border_offer(
            client_currency=client_currency,
            monthly_fee_foreign=monthly_fee_foreign,
            setup_fee_foreign=setup_fee_foreign,
            india_delivery_cost_inr=india_delivery_cost_inr,
            gst_lut_export=gst_lut_export,
        )

    @router.get("/roi-proposal")
    def roi_proposal(
        client_name: str = Query(default="Northwind Logistics US"),
        bottleneck: str = Query(default="Manual multi-vendor invoice reconciliation"),
        hours_saved_per_week: float = Query(default=25.0, ge=0.0),
        loaded_hourly_cost_usd: float = Query(default=65.0, ge=0.0),
        monthly_retainer_usd: float = Query(default=3_000.0, ge=0.0),
        setup_fee_usd: float = Query(default=2_000.0, ge=0.0),
        hitl_approved: bool = Query(default=False),
    ) -> dict[str, Any]:
        return eng.build_roi_proposal_pack(
            client_name=client_name,
            bottleneck=bottleneck,
            hours_saved_per_week=hours_saved_per_week,
            loaded_hourly_cost_usd=loaded_hourly_cost_usd,
            monthly_retainer_usd=monthly_retainer_usd,
            setup_fee_usd=setup_fee_usd,
            hitl_approved=hitl_approved,
        )

    @router.get("/shock-test")
    def shock_test(
        monthly_burn_inr: float = Query(default=120_000.0, ge=0.0),
        cash_reserve_inr: float = Query(default=1_200_000.0, ge=0.0),
        fx_shock_pct: float = Query(default=-6.0),
        dso_days: int = Query(default=60, ge=0),
        inflation_cpi_pct: float = Query(default=6.5),
        repo_rate_pct: float = Query(default=6.75),
        gdp_growth_pct: float = Query(default=4.8),
    ) -> dict[str, Any]:
        return eng.evaluate_market_regime_and_shocks(
            monthly_burn_inr=monthly_burn_inr,
            cash_reserve_inr=cash_reserve_inr,
            fx_shock_pct=fx_shock_pct,
            dso_days=dso_days,
            inflation_cpi_pct=inflation_cpi_pct,
            repo_rate_pct=repo_rate_pct,
            gdp_growth_pct=gdp_growth_pct,
        )

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            res = compile_v8b_market_influence_prompt(fmt=fmt, repo_root=eng.repo_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/build-everything")
    def build_everything(req: MarketInfluenceBuildRequest) -> dict[str, Any]:
        return eng.build_everything(output_dir=req.output_dir)

    return router


def render_market_influence_html_response() -> HTMLResponse:
    """Serve interactive V8B Global Influence & Practical Market War Room HTML."""
    return HTMLResponse(content=render_market_influence_html())
