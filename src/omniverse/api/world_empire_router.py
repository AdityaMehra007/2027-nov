"""FastAPI router and HTML console for World GDP, Money Flow & 12 Global Industries."""

from __future__ import annotations

from dataclasses import asdict
from decimal import Decimal

from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.enterprise.company_builder import (
    CompanyBlueprintRequest,
    FullCompanyBuilder,
)
from omniverse.global_money.industries_empire import GlobalIndustriesEngine
from omniverse.global_money.world_gdp_moneyflow import (
    AccountingEntry,
    DoubleEntryLedger,
    MacroBusinessStressScenario,
    WorldGDPMoneyFlowEngine,
)


class StressTestRequest(BaseModel):
    """Input payload for macro-to-business stress simulation."""

    name: str
    base_revenue_usd: Decimal
    cogs_pct: Decimal
    opex_usd: Decimal
    base_dso_days: Decimal
    dso_shock_days: Decimal
    gdp_growth_delta_pct: Decimal
    fx_shock_pct: Decimal


class LedgerSimulateRequest(BaseModel):
    """Input payload for double-entry cash-vs-pipeline ledger simulation."""

    pipeline_amount_usd: Decimal
    settled_cash_usd: Decimal


class CompanyBuildApiRequest(BaseModel):
    """Input payload for building a complete company blueprint."""

    company_name: str
    jurisdiction: str = "US_DELAWARE_AND_INDIA_GCC"
    industry_id: str = "IND-02"
    initial_authorized_shares: int = 10_000_000
    seed_capital_usd: Decimal = Decimal("250000.00")


def get_world_empire_router() -> APIRouter:
    """Create the World Empire API router."""
    router = APIRouter(prefix="/world-empire", tags=["World Empire"])
    gdp_engine = WorldGDPMoneyFlowEngine()
    ind_engine = GlobalIndustriesEngine()
    company_builder = FullCompanyBuilder()

    @router.get("/gdp")
    def get_world_gdp() -> dict:
        summary = gdp_engine.compute_world_gdp_summary()
        blocs = []
        for b in summary["blocs"]:
            item = asdict(b)
            item["net_exports_usd_t"] = str(b.net_exports_usd_t)
            item["gdp_usd_t"] = str(b.gdp_usd_t)
            blocs.append({k: str(v) if isinstance(v, Decimal) else v for k, v in item.items()})
        return {
            "blocs": blocs,
            "total_world_gdp_usd_t": str(summary["total_world_gdp_usd_t"]),
            "total_broad_money_m2_usd_t": str(summary["total_broad_money_m2_usd_t"]),
            "global_money_velocity": str(summary["global_money_velocity"]),
        }

    @router.get("/industries")
    def get_industries() -> dict:
        portfolio = ind_engine.build_portfolio_summary()
        industries = []
        for ind in portfolio["industries"]:
            item = asdict(ind)
            item["tier"] = ind.tier.value
            industries.append({k: str(v) if isinstance(v, Decimal) else v for k, v in item.items()})
        return {
            "industry_count": portfolio["industry_count"],
            "industries": industries,
            "total_theoretical_tam_usd_b": str(portfolio["total_theoretical_tam_usd_b"]),
            "model_classification": portfolio["model_classification"],
            "reconciled_collected_revenue_usd": str(portfolio["reconciled_collected_revenue_usd"]),
            "gate_status": portfolio["gate_status"],
        }

    @router.get("/industries/{industry_id}")
    def get_industry_blueprint(industry_id: str) -> dict:
        try:
            bp = ind_engine.generate_build_blueprint(industry_id)
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        return {k: str(v) if isinstance(v, Decimal) else v for k, v in bp.items()}

    @router.post("/stress-test")
    def run_stress_test(req: StressTestRequest) -> dict:
        scenario = MacroBusinessStressScenario(
            name=req.name,
            base_revenue_usd=req.base_revenue_usd,
            cogs_pct=req.cogs_pct,
            opex_usd=req.opex_usd,
            base_dso_days=req.base_dso_days,
            dso_shock_days=req.dso_shock_days,
            gdp_growth_delta_pct=req.gdp_growth_delta_pct,
            fx_shock_pct=req.fx_shock_pct,
        )
        res = gdp_engine.run_macro_business_stress(scenario)
        return {k: str(v) if isinstance(v, Decimal) else v for k, v in res.items()}

    @router.post("/ledger/simulate")
    def simulate_ledger(req: LedgerSimulateRequest) -> dict:
        ledger = DoubleEntryLedger()
        if req.pipeline_amount_usd > Decimal("0.00"):
            ledger.post_balanced_transaction(
                txn_id="PIPE-001",
                description="Pipeline / AR invoice issued (unsettled)",
                debits=[AccountingEntry("Accounts Receivable", "ASSET", req.pipeline_amount_usd)],
                credits=[AccountingEntry("Deferred Pipeline Revenue", "LIABILITY", req.pipeline_amount_usd)],
                is_settled_cash=False,
            )
        if req.settled_cash_usd > Decimal("0.00"):
            ledger.post_balanced_transaction(
                txn_id="CASH-001",
                description="Reconciled collected revenue settlement",
                debits=[AccountingEntry("Cash and Bank", "ASSET", req.settled_cash_usd)],
                credits=[AccountingEntry("Reconciled Collected Revenue", "REVENUE", req.settled_cash_usd)],
                is_settled_cash=True,
            )
        tb = ledger.trial_balance()
        return {k: str(v) if isinstance(v, Decimal) else v for k, v in tb.items()}

    @router.post("/company/build")
    def build_full_company(req: CompanyBuildApiRequest) -> dict:
        def _stringify_decimals(obj: object) -> object:
            if isinstance(obj, Decimal):
                return str(obj)
            if isinstance(obj, dict):
                return {k: _stringify_decimals(v) for k, v in obj.items()}
            if isinstance(obj, list):
                return [_stringify_decimals(v) for v in obj]
            return obj

        try:
            company = company_builder.build_company(
                CompanyBlueprintRequest(
                    company_name=req.company_name,
                    jurisdiction=req.jurisdiction,
                    industry_id=req.industry_id,
                    initial_authorized_shares=req.initial_authorized_shares,
                    seed_capital_usd=req.seed_capital_usd,
                )
            )
        except (KeyError, ValueError) as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return _stringify_decimals(company)  # type: ignore[return-value]

    return router


def render_world_empire_html_response() -> HTMLResponse:
    """Render the interactive World Empire War Room console."""
    html = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>OMNIVERSE WORLD EMPIRE — GDP, Money Flow & 12 Industries</title>
  <style>
    body { font-family: system-ui, sans-serif; background: #0b1020; color: #e2e8f0; margin: 0; padding: 24px; }
    h1 { color: #38bdf8; margin-bottom: 4px; }
    .sub { color: #94a3b8; margin-bottom: 24px; }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px; margin-bottom: 24px; }
    .two-col { display: grid; grid-template-columns: repeat(auto-fit, minmax(360px, 1fr)); gap: 16px; margin-top: 16px; }
    .card { background: #131c31; border: 1px solid #1e293b; border-radius: 10px; padding: 16px; }
    .val { font-size: 1.5rem; font-weight: 700; color: #34d399; }
    .warn { color: #fbbf24; font-size: 0.85rem; }
    table { width: 100%; border-collapse: collapse; margin-top: 12px; }
    th, td { text-align: left; padding: 10px; border-bottom: 1px solid #1e293b; font-size: 0.9rem; }
    th { color: #94a3b8; }
    button { background: #0284c7; color: #fff; border: 0; border-radius: 6px; padding: 6px 12px; cursor: pointer; font-weight: 600; }
    button:hover { background: #0369a1; }
    input { background: #0b1020; color: #e2e8f0; border: 1px solid #334155; border-radius: 6px; padding: 6px 8px; width: 100%; box-sizing: border-box; margin-bottom: 8px; }
    label { font-size: 0.8rem; color: #94a3b8; display: block; margin-bottom: 2px; }
    pre { background: #0b1020; border: 1px solid #1e293b; border-radius: 8px; padding: 12px; overflow-x: auto; font-size: 0.82rem; color: #a5f3fc; }
  </style>
</head>
<body>
  <h1>OMNIVERSE WORLD EMPIRE</h1>
  <p class="sub">Global GDP (C + I + G + X - M) · Money Velocity · 12 Million/Billion/Trillion-Dollar Industries · SecurityGovernor HITL Gated</p>
  <div class="grid" id="kpis"></div>
  <div class="card">
    <h2>8 Global Economic Blocs</h2>
    <table id="blocs"><thead><tr><th>Bloc</th><th>GDP ($T)</th><th>M2 ($T)</th><th>Net Exports ($T)</th><th>Growth %</th></tr></thead><tbody></tbody></table>
  </div>
  <div class="card" style="margin-top: 16px;">
    <h2>12 Global Industries (Click Inspect)</h2>
    <table id="inds"><thead><tr><th>ID</th><th>Industry</th><th>Tier</th><th>Theoretical TAM ($B)</th><th>Margin %</th><th>Blueprint</th></tr></thead><tbody></tbody></table>
  </div>
  <div class="two-col">
    <div class="card">
      <h2>Industry Build Blueprint</h2>
      <pre id="blueprintOut">Click "Inspect" on any industry above to view its Antigravity stack, modules, and verification gates.</pre>
    </div>
    <div class="card">
      <h2>Macro-to-Business Stress Test</h2>
      <label>Base Revenue (USD)</label><input id="rev" value="1000000.00" />
      <label>GDP Growth Delta (%)</label><input id="gdpDelta" value="-1.50" />
      <label>FX Shock (%)</label><input id="fxShock" value="2.00" />
      <label>DSO Shock (Days)</label><input id="dsoShock" value="15" />
      <button onclick="runStressTest()">Run Stress Simulation</button>
      <pre id="stressOut" style="margin-top:10px;">Ready.</pre>
    </div>
  </div>
  <script>
    async function inspectIndustry(id) {
      const bp = await fetch('/api/v1/world-empire/industries/' + id).then(r => r.json());
      document.getElementById('blueprintOut').textContent = JSON.stringify(bp, null, 2);
    }
    async function runStressTest() {
      const res = await fetch('/api/v1/world-empire/stress-test', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name: 'Interactive Macro Stress',
          base_revenue_usd: document.getElementById('rev').value,
          cogs_pct: '0.20',
          opex_usd: '400000.00',
          base_dso_days: '30',
          dso_shock_days: document.getElementById('dsoShock').value,
          gdp_growth_delta_pct: document.getElementById('gdpDelta').value,
          fx_shock_pct: document.getElementById('fxShock').value
        })
      }).then(r => r.json());
      document.getElementById('stressOut').textContent = JSON.stringify(res, null, 2);
    }
    async function load() {
      const [gdp, ind] = await Promise.all([
        fetch('/api/v1/world-empire/gdp').then(r => r.json()),
        fetch('/api/v1/world-empire/industries').then(r => r.json())
      ]);
      document.getElementById('kpis').innerHTML = `
        <div class="card"><div>World GDP</div><div class="val">$${gdp.total_world_gdp_usd_t}T</div></div>
        <div class="card"><div>Global M2 Velocity</div><div class="val">${gdp.global_money_velocity}x</div></div>
        <div class="card"><div>Theoretical TAM (12 Industries)</div><div class="val">$${ind.total_theoretical_tam_usd_b}B</div></div>
        <div class="card"><div>Settled Cash / Gate</div><div class="val">$${ind.reconciled_collected_revenue_usd}</div><div class="warn">${ind.gate_status}</div></div>
      `;
      document.querySelector('#blocs tbody').innerHTML = gdp.blocs.map(b =>
        `<tr><td>${b.name}</td><td>$${b.gdp_usd_t}T</td><td>$${b.broad_money_m2_usd_t}T</td><td>$${b.net_exports_usd_t}T</td><td>${b.real_growth_pct}%</td></tr>`
      ).join('');
      document.querySelector('#inds tbody').innerHTML = ind.industries.map(i =>
        `<tr><td>${i.industry_id}</td><td>${i.name}</td><td>${i.tier}</td><td>$${i.theoretical_tam_usd_b}B</td><td>${i.target_gross_margin_pct}%</td><td><button onclick="inspectIndustry('${i.industry_id}')">Inspect</button></td></tr>`
      ).join('');
    }
    load();
  </script>
</body>
</html>"""
    return HTMLResponse(content=html)
