"""FastAPI routes & dark-mode Command Console for OMNIVERSE V100,000,000.0."""

from __future__ import annotations

import html
from typing import Any, Dict, Optional

from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.omniversal import (
    ACADEMY_100_UNIVERSITIES,
    GLOBAL_PROBLEMS_100,
    OMEGA_100_CATALOG,
    GlobalMacroMarketsEngine,
    Omega100Engine,
    compile_omega_codex_prompt,
    list_universities,
    search_problems_solutions,
)

_macro_engine = GlobalMacroMarketsEngine()
_omega_engine = Omega100Engine()


class MoneyMarketRequest(BaseModel):
    instrument: str = "US_TBILL_91D"
    face_value_usd: float = 1_000_000.0
    discount_yield_pct: float = 4.85
    tenor_days: int = 91
    repo_rate_pct: float = 4.78
    hqla_usd: float = 12_500_000.0
    net_30d_outflow_usd: float = 10_000_000.0


class BondValuationRequest(BaseModel):
    issuer: str = "US_TREASURY_10Y"
    face_value_usd: float = 1_000.0
    coupon_rate_pct: float = 4.5
    ytm_pct: float = 4.5
    years_to_maturity: int = 10
    frequency: int = 2
    yield_2y_pct: float = 4.2
    yield_10y_pct: float = 4.5
    oas_spread_bps: float = 12.0


class CryptoMarketRequest(BaseModel):
    pair: str = "BTC-USDC"
    pool_base_reserve: float = 500.0
    pool_quote_reserve: float = 36_250_000.0
    trade_quote_in_usd: float = 725_000.0
    fee_bps: int = 30
    perp_price_usd: float = 73_100.0
    spot_price_usd: float = 72_500.0
    staking_apr_pct: float = 4.2
    slashing_penalty_prob: float = 0.01


class MacroPortfolioRequest(BaseModel):
    strategy_capital_usd: float = 500_000.0
    inflation_cpi_pct: float = 4.2
    repo_rate_pct: float = 5.25
    gdp_growth_pct: float = 6.8
    rebalance_trade_usd: float = 250_000.0


class OmegaExecuteRequest(BaseModel):
    alpha: int = 14
    beta: int = 6


def get_omega_router() -> APIRouter:
    """Build FastAPI router for Academy-100, Problems-100, Macro Markets & Omega-100."""
    router = APIRouter(prefix="/omega", tags=["OMNIVERSE V100,000,000.0 Omega Codex"])

    @router.get("/universities")
    def get_universities(
        region: Optional[str] = None,
        discipline: Optional[str] = None,
        query: Optional[str] = None,
        limit: int = 25,
    ) -> Dict[str, Any]:
        matches = list_universities(region=region, discipline=discipline, query=query, limit=limit)
        return {
            "version": "V100,000,000.0-OMNI-SINGULARITY-OMEGA",
            "total_indexed": len(ACADEMY_100_UNIVERSITIES),
            "returned": len(matches),
            "universities": [u.to_dict() for u in matches],
        }

    @router.get("/problems")
    def get_problems(
        domain: Optional[str] = None,
        query: Optional[str] = None,
        limit: int = 25,
    ) -> Dict[str, Any]:
        matches = search_problems_solutions(domain=domain, query=query, limit=limit)
        return {
            "version": "V100,000,000.0-OMNI-SINGULARITY-OMEGA",
            "total_indexed": len(GLOBAL_PROBLEMS_100),
            "returned": len(matches),
            "problems": [p.to_dict() for p in matches],
        }

    @router.post("/markets/money")
    def evaluate_money_market(req: MoneyMarketRequest) -> Dict[str, Any]:
        return _macro_engine.analyze_money_market(**req.model_dump())

    @router.post("/markets/bond")
    def evaluate_bond_market(req: BondValuationRequest) -> Dict[str, Any]:
        return _macro_engine.price_fixed_income_bond(**req.model_dump())

    @router.post("/markets/crypto")
    def evaluate_crypto_market(req: CryptoMarketRequest) -> Dict[str, Any]:
        return _macro_engine.analyze_crypto_market(**req.model_dump())

    @router.post("/markets/macro")
    def evaluate_macro_portfolio(req: MacroPortfolioRequest) -> Dict[str, Any]:
        return _macro_engine.simulate_global_macro_portfolio(**req.model_dump())

    @router.get("/projects")
    def list_omega_projects(limit: int = 25) -> Dict[str, Any]:
        sliced = OMEGA_100_CATALOG[: max(1, limit)]
        return {
            "version": "V100,000,000.0-OMNI-SINGULARITY-OMEGA",
            "total_projects": len(OMEGA_100_CATALOG),
            "returned": len(sliced),
            "projects": [p.to_dict() for p in sliced],
        }

    @router.post("/projects/execute-all")
    def execute_all_omega_projects(req: OmegaExecuteRequest) -> Dict[str, Any]:
        return _omega_engine.execute_all(alpha=req.alpha, beta=req.beta)

    @router.get("/prompt/omega")
    def get_omega_prompt(
        fmt: str = "markdown",
        company: str = "Aditya Sovereign Megacorp",
        include_body: bool = False,
    ) -> Dict[str, Any]:
        res = compile_omega_codex_prompt(fmt=fmt, founder_company=company)
        if not include_body:
            res = {k: v for k, v in res.items() if k != "content"}
        return res

    return router


def render_omega_html_response() -> HTMLResponse:
    """Render dark-mode Command Console for OMNIVERSE V100,000,000.0."""
    top_unis = "\n".join(
        f"<tr><td>#{u.rank:03d}</td><td>{html.escape(u.name)}</td><td>{html.escape(u.flagship_discipline)}</td>"
        f"<td>{html.escape(u.signature_paper_title)} ({u.signature_paper_year})</td></tr>"
        for u in ACADEMY_100_UNIVERSITIES[:10]
    )
    sample_probs = "\n".join(
        f"<tr><td>{html.escape(p.problem_id)}</td><td>{html.escape(p.domain)}</td><td>{html.escape(p.title)}</td>"
        f"<td><code>{html.escape(p.governing_equation)}</code></td></tr>"
        for p in GLOBAL_PROBLEMS_100[:8]
    )
    content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <title>OMNIVERSE V100,000,000.0 — Academy, Global Markets & Omega-100</title>
  <style>
    body {{ font-family: system-ui, sans-serif; background: #050814; color: #e2e8f0; margin: 2rem; }}
    h1 {{ color: #38bdf8; margin-bottom: 0.25rem; }}
    .sub {{ color: #94a3b8; margin-bottom: 1.5rem; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 0.9rem; margin-bottom: 1.5rem; }}
    .card {{ background: #0f172a; border: 1px solid #1e293b; border-radius: 8px; padding: 1rem; }}
    .k {{ color: #a78bfa; font-size: 0.8rem; font-weight: 600; }}
    .v {{ font-size: 1.4rem; font-weight: 700; margin-top: 0.25rem; }}
    table {{ width: 100%; border-collapse: collapse; background: #0f172a; border-radius: 8px; overflow: hidden; margin-top: 1rem; margin-bottom: 1.5rem; }}
    th, td {{ text-align: left; padding: 0.65rem 0.9rem; border-bottom: 1px solid #1e293b; font-size: 0.88rem; }}
    th {{ background: #1e293b; color: #7dd3fc; }}
  </style>
</head>
<body>
  <h1>OMNIVERSE V100,000,000.0 // OMNI-SINGULARITY-OMEGA</h1>
  <p class="sub">Academy-100 Universities · 100 Solved Global Problems · Money/Bond/Crypto Macro Simulation (Governor Gated &gt;$10k USD) · 400 Unified Executable Systems</p>
  <div class="grid">
    <div class="card"><div class="k">Academy-100 Universities</div><div class="v">100 / 100</div></div>
    <div class="card"><div class="k">Problems &amp; Solutions Atlas</div><div class="v">100 / 100</div></div>
    <div class="card"><div class="k">Executable Systems (Omega+Cosmos)</div><div class="v">400 / 400</div></div>
    <div class="card"><div class="k">Security Governor Gate</div><div class="v">&gt;$10,000 USD HMAC</div></div>
  </div>
  <h2>Top Universities &amp; Research Lineage</h2>
  <table><thead><tr><th>Rank</th><th>Institution</th><th>Discipline</th><th>Signature Paper</th></tr></thead><tbody>{top_unis}</tbody></table>
  <h2>Global Hard Problems &amp; Mathematical Solutions</h2>
  <table><thead><tr><th>ID</th><th>Domain</th><th>Problem</th><th>Equation / Algorithm</th></tr></thead><tbody>{sample_probs}</tbody></table>
</body>
</html>"""
    return HTMLResponse(content=content)
