"""FastAPI routes & dark-mode Command Console for Sovereign Megacorp-OS (V1,000,000.0)."""

from __future__ import annotations

import html
from typing import Any, Dict, List, Optional

from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from omniverse.megacorp import (
    GLOBAL_JURISDICTIONS,
    GLOBAL_MARKET_TAXONOMY,
    GLOBAL_WEALTH_ARCHETYPES,
    INVESTOR_PANEL_PROFILES,
    TOP_1000_COMPANIES,
    SovereignMegacorpOS,
    compile_infinity_prompt,
    search_top1000,
)

_megacorp_os = SovereignMegacorpOS()


class ComplianceCheckRequest(BaseModel):
    """Jurisdictional compliance and macro market evaluation request."""

    jurisdictions: List[str] = Field(default_factory=lambda: ["US", "INDIA", "EU"])
    handles_personal_data: bool = True
    deploys_autonomous_ai: bool = True
    cross_border_transfer_usd: float = 0.0


class WealthSimRequest(BaseModel):
    """Money-making flywheel & capital efficiency simulation request."""

    archetype_code: str = "AI_SAAS_COMPOUNDER"
    monthly_customers: int = 100
    arpu_usd: float = 299.0
    cac_usd: float = 500.0
    monthly_churn_rate: float = 0.025
    reconciled_cash_usd: float = 120_000.0
    pipeline_value_usd: float = 480_000.0
    wacc_pct: float = 10.5


class SharkTankPitchRequest(BaseModel):
    """Shark Tank / Venture / Institutional deal evaluation request."""

    company_name: str = "Omniverse Sovereign Corp"
    ask_usd: float = 500_000.0
    offered_equity_pct: float = 10.0
    trailing_12m_revenue_usd: float = 1_000_000.0
    growth_rate_yoy_pct: float = 120.0
    gross_margin_pct: float = 78.0
    net_margin_pct: float = 18.0
    proprietary_moat: bool = True
    royalty_per_unit_pct: float = 0.0
    participating_preferred_multiple: float = 1.0


class SynthesizeMegacorpRequest(BaseModel):
    """Master Vision, Mission & Operating Constitution synthesis request."""

    founder_company_name: str = "Aditya Omniverse Megacorp"
    primary_sector: str = "AI_COMPUTE"
    jurisdictions: List[str] = Field(default_factory=lambda: ["US", "INDIA", "EU", "SINGAPORE"])
    target_ask_usd: float = 2_000_000.0
    offered_equity_pct: float = 8.0


def get_megacorp_router() -> APIRouter:
    """Build FastAPI router exposing Top-1,000, Compliance, Wealth, Shark Tank & Synthesis."""
    router = APIRouter(prefix="/megacorp", tags=["Sovereign Megacorp-OS V1,000,000.0"])

    @router.get("/top1000")
    def get_top1000(
        query: Optional[str] = None,
        sector: Optional[str] = None,
        region: Optional[str] = None,
        limit: int = 50,
    ) -> Dict[str, Any]:
        matches = search_top1000(query=query, sector=sector, region=region, limit=limit)
        return {
            "version": "V1,000,000.0-MEGACORP-OS",
            "total_indexed": len(TOP_1000_COMPANIES),
            "returned": len(matches),
            "companies": [c.to_dict() for c in matches],
        }

    @router.post("/compliance/check")
    def check_compliance(req: ComplianceCheckRequest) -> Dict[str, Any]:
        return _megacorp_os.regulatory_markets.evaluate_compliance(
            jurisdictions=req.jurisdictions,
            handles_personal_data=req.handles_personal_data,
            deploys_autonomous_ai=req.deploys_autonomous_ai,
            cross_border_transfer_usd=req.cross_border_transfer_usd,
        )

    @router.post("/money-engine/simulate")
    def simulate_money_engine(req: WealthSimRequest) -> Dict[str, Any]:
        return _megacorp_os.wealth_engine.simulate_wealth_engine(
            archetype_code=req.archetype_code,
            monthly_customers=req.monthly_customers,
            arpu_usd=req.arpu_usd,
            cac_usd=req.cac_usd,
            monthly_churn_rate=req.monthly_churn_rate,
            reconciled_cash_usd=req.reconciled_cash_usd,
            pipeline_value_usd=req.pipeline_value_usd,
            wacc_pct=req.wacc_pct,
        )

    @router.post("/shark-tank/pitch")
    def evaluate_shark_pitch(req: SharkTankPitchRequest) -> Dict[str, Any]:
        return _megacorp_os.investor_panel.evaluate_pitch(
            company_name=req.company_name,
            ask_usd=req.ask_usd,
            offered_equity_pct=req.offered_equity_pct,
            trailing_12m_revenue_usd=req.trailing_12m_revenue_usd,
            growth_rate_yoy_pct=req.growth_rate_yoy_pct,
            gross_margin_pct=req.gross_margin_pct,
            net_margin_pct=req.net_margin_pct,
            proprietary_moat=req.proprietary_moat,
            royalty_per_unit_pct=req.royalty_per_unit_pct,
            participating_preferred_multiple=req.participating_preferred_multiple,
        )

    @router.post("/company/synthesize")
    def synthesize_company(req: SynthesizeMegacorpRequest) -> Dict[str, Any]:
        return _megacorp_os.synthesize_megacorp(
            founder_company_name=req.founder_company_name,
            primary_sector=req.primary_sector,
            jurisdictions=req.jurisdictions,
            target_ask_usd=req.target_ask_usd,
            offered_equity_pct=req.offered_equity_pct,
        )

    @router.get("/prompt/supreme")
    def get_supreme_prompt(
        fmt: str = "markdown",
        company: str = "Aditya Sovereign Megacorp",
        include_body: bool = False,
    ) -> Dict[str, Any]:
        res = compile_infinity_prompt(fmt=fmt, founder_company=company)
        if not include_body:
            res = {k: v for k, v in res.items() if k != "content"}
        return res

    return router


def render_megacorp_console_html() -> str:
    """Render dark-mode Command Console uniting Top-1,000, Govs, Wealth & Shark Tank."""
    sample_cos = "\n".join(
        f"<tr><td>#{c.rank}</td><td>{html.escape(c.company_name)}</td><td>{html.escape(c.sector)}</td>"
        f"<td>{c.gross_margin_pct}%</td><td>{html.escape(c.is_building_present)}</td></tr>"
        for c in TOP_1000_COMPANIES[:10]
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <title>OMNIVERSE V1,000,000.0 — Sovereign Megacorp-OS</title>
  <style>
    body {{ font-family: system-ui, sans-serif; background: #060913; color: #e2e8f0; margin: 2rem; }}
    h1 {{ color: #fbbf24; margin-bottom: 0.25rem; }}
    .sub {{ color: #94a3b8; margin-bottom: 1.5rem; }}
    .stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 0.9rem; margin-bottom: 1.5rem; }}
    .card {{ background: #0f172a; border: 1px solid #1e293b; border-radius: 8px; padding: 1rem; }}
    .k {{ color: #7dd3fc; font-size: 0.8rem; font-weight: 600; }}
    .v {{ font-size: 1.45rem; font-weight: 700; margin-top: 0.25rem; }}
    button {{ background: #d97706; color: #fff; border: 0; padding: 0.65rem 1.1rem; border-radius: 6px; cursor: pointer; font-weight: 600; margin-right: 0.6rem; }}
    pre {{ background: #0f172a; border: 1px solid #1e293b; padding: 1rem; border-radius: 8px; overflow-x: auto; }}
    table {{ width: 100%; border-collapse: collapse; background: #0f172a; border-radius: 8px; overflow: hidden; margin-top: 1rem; }}
    th, td {{ text-align: left; padding: 0.65rem 0.9rem; border-bottom: 1px solid #1e293b; font-size: 0.9rem; }}
    th {{ background: #1e293b; color: #fde68a; }}
  </style>
</head>
<body>
  <h1>OMNIVERSE V1,000,000.0 SOVEREIGN MEGACORP-OS</h1>
  <p class="sub">1,000 Global Companies (Past/Present/Future) · {len(GLOBAL_JURISDICTIONS)} Jurisdictions · {len(GLOBAL_MARKET_TAXONOMY)} Market Classes · {len(GLOBAL_WEALTH_ARCHETYPES)} Wealth Archetypes · {len(INVESTOR_PANEL_PROFILES)} Shark/VC Evaluators</p>
  <div class="stats">
    <div class="card"><div class="k">TOP COMPANIES INDEXED</div><div class="v">1,000</div></div>
    <div class="card"><div class="k">GOVERNMENTS &amp; MARKETS</div><div class="v">{len(GLOBAL_JURISDICTIONS)} / {len(GLOBAL_MARKET_TAXONOMY)}</div></div>
    <div class="card"><div class="k">MONEY ARCHETYPES</div><div class="v">{len(GLOBAL_WEALTH_ARCHETYPES)} + 50</div></div>
    <div class="card"><div class="k">SHARK &amp; VC PANEL</div><div class="v">{len(INVESTOR_PANEL_PROFILES)} Investors</div></div>
  </div>
  <div>
    <button onclick="synth()">Synthesize Master Megacorp OS</button>
    <button onclick="pitch()">Run Shark Tank + VC Evaluation</button>
  </div>
  <pre id="out">Ready: Core Alpha + Core Beta + Top-1,000 + Cosmos-300 unified under Air-Gapped Security Governor.</pre>
  <h2>Global Flagships Preview (1,000 Total)</h2>
  <table>
    <thead><tr><th>Rank</th><th>Company</th><th>Sector</th><th>GM%</th><th>Present Build</th></tr></thead>
    <tbody>{sample_cos}</tbody>
  </table>
  <script>
    async function synth() {{
      const r = await fetch('/api/v1/megacorp/company/synthesize', {{method: 'POST', headers: {{'Content-Type': 'application/json'}}, body: JSON.stringify({{}})}});
      document.getElementById('out').textContent = JSON.stringify(await r.json(), null, 2);
    }}
    async function pitch() {{
      const r = await fetch('/api/v1/megacorp/shark-tank/pitch', {{method: 'POST', headers: {{'Content-Type': 'application/json'}}, body: JSON.stringify({{}})}});
      document.getElementById('out').textContent = JSON.stringify(await r.json(), null, 2);
    }}
  </script>
</body>
</html>"""


def render_megacorp_html_response() -> HTMLResponse:
    """FastAPI HTMLResponse wrapper for /megacorp interactive console."""
    return HTMLResponse(content=render_megacorp_console_html())
