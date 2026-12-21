"""PROJECT OMEGA V18B — Quantitative Allocation, Paper Rebalance & Build-Everything Engine (ADR-0024)."""

from __future__ import annotations

import hashlib
import html
import json
import sqlite3
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from omniverse.global_money.tax_fx import (
    DEFAULT_FX_RATES_INR,
    compare_currency_purchasing_power,
)
from omniverse.investments_v18b.universe import (
    ASSET_CLASSES_24,
    FINANCIAL_RISK_MODELS_12,
    INVESTMENT_STRATEGIES_16,
    list_full_investment_universe,
)
from omniverse.modules.intelligence.derivatives import DerivativesEngine
from omniverse.modules.intelligence.quant_engine import Backtester

REPO_ROOT = Path(__file__).resolve().parents[3]
V18B_VERSION_TAG = "V18,000,000,000.0-GLOBAL-INVESTMENTS-PORTFOLIO-OS-OMNIVERSE"

_RISK_WEIGHTS: dict[str, dict[str, float]] = {
    "CONSERVATIVE": {
        "LIQUID_TBILLS_RUNWAY": 25.0,
        "SOVEREIGN_INFLATION_DEBT": 35.0,
        "INDIA_CORE_EQUITY_INDEX": 15.0,
        "GLOBAL_US_EQUITY_ACWI": 12.0,
        "GOLD_REAL_ASSETS_REITS": 10.0,
        "SYSTEMATIC_HEDGED_SATELLITE": 3.0,
    },
    "BALANCED": {
        "LIQUID_TBILLS_RUNWAY": 15.0,
        "SOVEREIGN_INFLATION_DEBT": 20.0,
        "INDIA_CORE_EQUITY_INDEX": 25.0,
        "GLOBAL_US_EQUITY_ACWI": 22.0,
        "GOLD_REAL_ASSETS_REITS": 12.0,
        "SYSTEMATIC_HEDGED_SATELLITE": 6.0,
    },
    "GROWTH": {
        "LIQUID_TBILLS_RUNWAY": 10.0,
        "SOVEREIGN_INFLATION_DEBT": 10.0,
        "INDIA_CORE_EQUITY_INDEX": 32.0,
        "GLOBAL_US_EQUITY_ACWI": 30.0,
        "GOLD_REAL_ASSETS_REITS": 10.0,
        "SYSTEMATIC_HEDGED_SATELLITE": 8.0,
    },
    "BARBELL": {
        "LIQUID_TBILLS_RUNWAY": 40.0,
        "SOVEREIGN_INFLATION_DEBT": 35.0,
        "INDIA_CORE_EQUITY_INDEX": 7.0,
        "GLOBAL_US_EQUITY_ACWI": 8.0,
        "GOLD_REAL_ASSETS_REITS": 5.0,
        "SYSTEMATIC_HEDGED_SATELLITE": 5.0,
    },
}

# Educational reference real-return & annual-volatility bands by profile (NEVER guaranteed returns).
_PROFILE_BANDS: dict[str, dict[str, tuple[float, float]]] = {
    "CONSERVATIVE": {"LOW": (0.015, 0.05), "BASE": (0.032, 0.05), "HIGH": (0.050, 0.06)},
    "BALANCED": {"LOW": (0.020, 0.11), "BASE": (0.055, 0.11), "HIGH": (0.085, 0.13)},
    "GROWTH": {"LOW": (0.015, 0.16), "BASE": (0.070, 0.16), "HIGH": (0.110, 0.18)},
    "BARBELL": {"LOW": (0.022, 0.08), "BASE": (0.052, 0.09), "HIGH": (0.092, 0.12)},
}

# Deterministic synthetic benchmark equity price series (educational VaR/Sharpe demonstration with realistic drawdowns).
_SAMPLE_INDEX_SERIES: tuple[float, ...] = (
    100.0, 98.2, 101.0, 97.4, 95.1, 98.8, 102.4, 99.0, 96.3, 100.5,
    103.8, 99.4, 95.8, 98.2, 102.7, 105.9, 101.2, 98.5, 103.1, 106.4,
    104.2, 100.8, 105.0, 109.2,
)


def _utc_now_iso() -> str:
    return datetime.now(tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _compound_real_wealth(
    *,
    principal_inr: float,
    monthly_sip_inr: float,
    years: int,
    arith_real_rate: float,
    annual_vol: float,
    fee_drag: float = 0.0025,
) -> dict[str, float]:
    """Compute geometric compounding incorporating volatility variance drag (r - 0.5*sigma^2 - fee)."""
    geom_rate = arith_real_rate - 0.5 * (annual_vol ** 2) - fee_drag
    monthly_rate = geom_rate / 12.0
    total_months = years * 12
    balance = float(principal_inr)
    for _ in range(total_months):
        balance = (balance + monthly_sip_inr) * (1.0 + monthly_rate)
    contributed = principal_inr + (monthly_sip_inr * total_months)
    return {
        "effective_geometric_real_cagr_pct": round(geom_rate * 100.0, 2),
        "total_contributed_inr": round(contributed, 2),
        "final_real_inr": round(balance, 2),
        "cumulative_real_gain_inr": round(balance - contributed, 2),
    }


def _ensure_investments_schema(conn: sqlite3.Connection) -> None:
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS paper_rebalances (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            mode TEXT NOT NULL,
            risk_profile TEXT NOT NULL,
            capital_inr REAL NOT NULL,
            target_weights_json TEXT NOT NULL,
            live_broker_orders_executed INTEGER NOT NULL,
            real_settled_revenue_inr REAL NOT NULL,
            security_status TEXT NOT NULL,
            prev_hash TEXT NOT NULL,
            row_hash TEXT NOT NULL,
            created_at_utc TEXT NOT NULL
        )
        """
    )


def _checkpoint(conn: sqlite3.Connection) -> None:
    conn.commit()
    try:
        conn.execute("PRAGMA wal_checkpoint(TRUNCATE);")
    except sqlite3.Error:
        pass


def _render_asset_simulator_script(asset: dict[str, Any]) -> str:
    aid = asset["asset_id"]
    name = asset["name"]
    slug = asset["script_slug"]
    era = asset["era"]
    return f'''"""Educational Risk & Fee-Drag Simulator for {aid}: {name} ({era})."""

from __future__ import annotations

import json
import sys

ASSET_SPEC = {json.dumps(asset, indent=4)}


def simulate_allocation_slice(
    *,
    slice_inr: float = 100000.0,
    years: int = 10,
    assumed_real_cagr: float = 0.055,
    annual_vol: float = 0.12,
    annual_fee_drag: float = 0.0025,
) -> dict:
    """Compute educational geometric-variance-adjusted projection in PAPER_SIMULATION mode only."""
    if slice_inr <= 0.0 or years < 1:
        raise ValueError("slice_inr must be > 0 and years >= 1")
    geom_cagr = assumed_real_cagr - 0.5 * (annual_vol ** 2) - annual_fee_drag
    projected_real = round(slice_inr * ((1.0 + geom_cagr) ** years), 2)
    return {{
        "asset_id": "{aid}",
        "script_slug": "{slug}",
        "era": "{era}",
        "mode": "PAPER_SIMULATION",
        "educational_quant_model_only": True,
        "guaranteed_returns_offered": False,
        "real_settled_revenue_inr": 0.0,
        "principal_inr": round(slice_inr, 2),
        "years": years,
        "geometric_real_cagr_pct": round(geom_cagr * 100.0, 2),
        "projected_real_inr": projected_real,
    }}


if __name__ == "__main__":
    cap = float(sys.argv[1]) if len(sys.argv) > 1 else 100000.0
    print(json.dumps(simulate_allocation_slice(slice_inr=cap), indent=2))
'''


def render_investments_v18b_html() -> str:
    """Render interactive V18B /investments Global Asset Universe & Fiduciary Allocation War Room HTML."""
    uni = list_full_investment_universe()
    asset_rows = "\n".join(
        (
            f"<tr><td><code>{html.escape(a['asset_id'])}</code></td>"
            f"<td><span class='badge era-{html.escape(a['era'].lower())}'>{html.escape(a['era'])}</span></td>"
            f"<td><code>{html.escape(a['asset_class'])}</code></td>"
            f"<td><strong>{html.escape(a['name'])}</strong></td>"
            f"<td>{html.escape(a['liquidity_horizon'])}</td>"
            f"<td>{html.escape(a['historical_vol_band_pct'])}</td>"
            f"<td>{html.escape(a['max_drawdown_risk_pct'])}</td></tr>"
        )
        for a in uni["asset_classes_24"]
    )
    strat_rows = "\n".join(
        (
            f"<tr><td><code>{html.escape(s['strategy_id'])}</code></td>"
            f"<td><strong>{html.escape(s['name'])}</strong></td>"
            f"<td>{html.escape(s['school'])}</td>"
            f"<td><code>{html.escape(s['core_formula_or_rule'])}</code></td>"
            f"<td>{html.escape(s['key_failure_mode'])}</td></tr>"
        )
        for s in uni["strategies_16"]
    )
    risk_rows = "\n".join(
        (
            f"<tr><td><code>{html.escape(r['risk_id'])}</code></td>"
            f"<td><strong>{html.escape(r['name'])}</strong></td>"
            f"<td><code>{html.escape(r['formula'])}</code></td>"
            f"<td>{html.escape(r['hard_guardrail'])}</td></tr>"
        )
        for r in uni["risk_models_12"]
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>OMEGA V18B — Global Investments, Asset Universes &amp; Fiduciary Capital OS</title>
  <style>
    :root {{
      --bg: #050a14; --panel: #0f172a; --border: #1e293b;
      --text: #e2e8f0; --muted: #94a3b8; --accent: #38bdf8;
      --green: #10b981; --amber: #f59e0b;
    }}
    body {{ margin: 0; font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif; background: var(--bg); color: var(--text); padding: 24px; line-height: 1.5; }}
    .wrap {{ max-width: 1380px; margin: 0 auto; }}
    .hero {{ background: linear-gradient(135deg, #0b132b, #1e1b4b); border: 1px solid #334155; border-radius: 14px; padding: 24px; margin-bottom: 20px; }}
    h1 {{ margin: 0 0 8px 0; font-size: 1.7rem; color: #f8fafc; }}
    .sub {{ color: var(--muted); font-size: 0.94rem; }}
    .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 14px; margin: 18px 0; }}
    .card {{ background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 16px; min-width: 0; }}
    .kpi-lbl {{ font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); }}
    .kpi-val {{ font-size: 0.96rem; font-weight: 700; color: var(--accent); overflow-wrap: anywhere; }}
    .kpi-val.green {{ color: var(--green); }}
    .kpi-val.amber {{ color: var(--amber); }}
    .panel {{ background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 18px; margin-bottom: 18px; overflow-x: auto; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.85rem; }}
    th, td {{ text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--border); }}
    th {{ color: var(--muted); font-weight: 600; }}
    code {{ background: #070d1a; padding: 2px 6px; border-radius: 5px; color: #7dd3fc; font-size: 0.81rem; }}
    td:first-child code, .badge {{ white-space: nowrap; }}
    .badge {{ display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 0.73rem; font-weight: 700; }}
    .era-past {{ background: #334155; color: #e2e8f0; }}
    .era-present {{ background: #065f46; color: #6ee7b7; }}
    .era-future {{ background: #1e3a8a; color: #93c5fd; }}
    .controls {{ display: flex; gap: 10px; flex-wrap: wrap; align-items: center; margin-bottom: 12px; }}
    input, select, button {{ background: #070d1a; color: var(--text); border: 1px solid #334155; border-radius: 8px; padding: 8px 12px; }}
    button {{ background: #0284c7; border-color: #0ea5e9; font-weight: 600; cursor: pointer; }}
    pre {{ background: #030712; border: 1px solid var(--border); border-radius: 10px; padding: 14px; overflow-x: auto; font-size: 0.82rem; }}
  </style>
</head>
<body>
<div class="wrap">
  <div class="hero">
    <h1>PROJECT OMEGA V18B — Global Investments, Asset Universes &amp; Fiduciary Capital OS</h1>
    <div class="sub">
      <code>{html.escape(V18B_VERSION_TAG)}</code> | <strong>EDUCATIONAL QUANT MODEL ONLY (NOT FINANCIAL ADVICE / ZERO GUARANTEED RETURNS)</strong> |
      Reconciled Collected Revenue = <strong>INR 0.00</strong> (isolated from Paper Simulation) | <strong>SecurityGovernor = GATED_PENDING_APPROVAL</strong>
    </div>
  </div>

  <div class="kpis">
    <div class="card"><div class="kpi-lbl">Past/Present/Future Assets</div><div class="kpi-val">24 Asset Classes</div></div>
    <div class="card"><div class="kpi-lbl">Portfolio Methodologies</div><div class="kpi-val">16 Global Strategies</div></div>
    <div class="card"><div class="kpi-lbl">Risk &amp; Ruin Laws</div><div class="kpi-val">12 Math &amp; Tail Models</div></div>
    <div class="card"><div class="kpi-lbl">Live Broker Execution</div><div class="kpi-val amber">GATED_PENDING_APPROVAL</div></div>
    <div class="card"><div class="kpi-lbl">Guaranteed Returns</div><div class="kpi-val green">NONE (0x Leverage Default)</div></div>
  </div>

  <div class="panel">
    <h2>Quantitative Portfolio &amp; VaR Simulator (Paper Model Only)</h2>
    <div class="controls">
      <label>Capital (INR): <input id="cap" type="number" value="1200000" min="1000" /></label>
      <label>Years: <input id="yrs" type="number" value="15" min="1" max="50" /></label>
      <label>Monthly SIP (INR): <input id="sip" type="number" value="25000" min="0" /></label>
      <label>Profile:
        <select id="prof">
          <option value="BALANCED" selected>BALANCED</option>
          <option value="CONSERVATIVE">CONSERVATIVE</option>
          <option value="GROWTH">GROWTH</option>
          <option value="BARBELL">BARBELL</option>
        </select>
      </label>
      <button onclick="runAlloc()">Simulate Allocation</button>
      <a href="/api/v1/investments/overview" style="color:#38bdf8">JSON Overview</a> &nbsp;|&nbsp;
      <a href="/nexus" style="color:#38bdf8">Sovereign Nexus</a>
    </div>
    <pre id="allocOut">Click "Simulate Allocation" or query GET /api/v1/investments/allocate</pre>
  </div>

  <div class="panel">
    <h2>24 Past / Present / Future Asset Classes</h2>
    <table><thead><tr><th>ID</th><th>Era</th><th>Class</th><th>Name</th><th>Liquidity</th><th>Vol Band</th><th>Max Drawdown</th></tr></thead>
    <tbody>{asset_rows}</tbody></table>
  </div>

  <div class="panel">
    <h2>16 Institutional Investment Strategies</h2>
    <table><thead><tr><th>ID</th><th>Strategy</th><th>School</th><th>Core Rule</th><th>Failure Mode</th></tr></thead>
    <tbody>{strat_rows}</tbody></table>
  </div>

  <div class="panel">
    <h2>12 Financial Risk &amp; Variance-Drag Laws</h2>
    <table><thead><tr><th>ID</th><th>Law</th><th>Formula</th><th>Hard Guardrail</th></tr></thead>
    <tbody>{risk_rows}</tbody></table>
  </div>
</div>
<script>
async function runAlloc() {{
  const cap = Number(document.getElementById('cap').value || 1200000);
  const yrs = Number(document.getElementById('yrs').value || 15);
  const sip = Number(document.getElementById('sip').value || 25000);
  const prof = document.getElementById('prof').value;
  const out = document.getElementById('allocOut');
  out.textContent = 'Querying /api/v1/investments/allocate...';
  const r = await fetch(`/api/v1/investments/allocate?investable_capital_inr=${{cap}}&horizon_years=${{yrs}}&monthly_contribution_inr=${{sip}}&risk_profile=${{prof}}`);
  out.textContent = JSON.stringify(await r.json(), null, 2);
}}
</script>
</body>
</html>
"""


class InvestmentsV18BEngine:
    """Quantitative portfolio math, Monte Carlo VaR/Greeks, paper rebalance WAL DB & Builder (V18B)."""

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (repo_root or REPO_ROOT).resolve()

    def _default_db_path(self) -> Path:
        return self.repo_root / "investments_v18b_suite" / "investments_v18b.db"

    def verify_hash_chain(self, db_path: Path) -> bool:
        """Verify SHA-256 hash chain over all paper_rebalances rows."""
        resolved = Path(db_path)
        if not resolved.is_file():
            return False
        with closing(sqlite3.connect(resolved)) as conn:
            rows = conn.execute(
                """
                SELECT mode, risk_profile, capital_inr, target_weights_json,
                       live_broker_orders_executed, real_settled_revenue_inr,
                       security_status, prev_hash, row_hash, created_at_utc
                FROM paper_rebalances
                ORDER BY id ASC
                """
            ).fetchall()
        expected_prev = "0" * 64
        for row in rows:
            (
                mode,
                profile,
                cap,
                w_json,
                live_orders,
                settled_rev,
                sec_status,
                prev_hash,
                row_hash,
                created_utc,
            ) = row
            if prev_hash != expected_prev:
                return False
            payload = f"{prev_hash}|{mode}|{profile}|{cap:.2f}|{w_json}|{live_orders}|{settled_rev:.2f}|{sec_status}|{created_utc}"
            if _sha256_bytes(payload.encode()) != row_hash:
                return False
            expected_prev = row_hash
        return True

    def analyze_asset_allocation(
        self,
        *,
        investable_capital_inr: float,
        horizon_years: int = 10,
        risk_profile: str = "BALANCED",
        monthly_contribution_inr: float = 0.0,
        hitl_approved: bool = False,
    ) -> dict[str, Any]:
        """Compute risk-targeted educational allocation, variance-drag compounding scenarios & Monte Carlo VaR."""
        cap = float(investable_capital_inr)
        if cap <= 0.0:
            raise ValueError("investable_capital_inr must be strictly positive")
        if horizon_years < 1:
            raise ValueError("horizon_years must be >= 1")
        if monthly_contribution_inr < 0.0:
            raise ValueError("monthly_contribution_inr must be non-negative")

        norm_profile = risk_profile.strip().upper()
        if norm_profile not in _RISK_WEIGHTS:
            raise ValueError(f"Unsupported risk_profile {risk_profile!r}; choose from {sorted(_RISK_WEIGHTS)}")

        weights = dict(_RISK_WEIGHTS[norm_profile])
        allocations_inr = {bucket: round(cap * (pct / 100.0), 2) for bucket, pct in weights.items()}
        runway_reserve = allocations_inr["LIQUID_TBILLS_RUNWAY"]

        bands = _PROFILE_BANDS[norm_profile]
        scenarios = {
            name: _compound_real_wealth(
                principal_inr=cap,
                monthly_sip_inr=float(monthly_contribution_inr),
                years=horizon_years,
                arith_real_rate=r_val,
                annual_vol=v_val,
            )
            for name, (r_val, v_val) in bands.items()
        }

        bt = Backtester()
        trend_metrics = bt.run_trend_following_backtest(list(_SAMPLE_INDEX_SERIES))
        var_metrics = bt.run_monte_carlo_var(list(_SAMPLE_INDEX_SERIES), num_simulations=300, horizon_days=30)
        greeks = DerivativesEngine().calculate_black_scholes_greeks(
            spot=100.0,
            strike=95.0,
            time_to_maturity_years=0.5,
            risk_free_rate=0.065,
            volatility=0.18,
        )
        fx_equiv = compare_currency_purchasing_power(amount_inr=cap)

        sec_status = "HITL_APPROVED" if hitl_approved else "GATED_PENDING_APPROVAL"
        return {
            "version": V18B_VERSION_TAG,
            "risk_profile": norm_profile,
            "investable_capital_inr": round(cap, 2),
            "horizon_years": horizon_years,
            "monthly_contribution_inr": round(float(monthly_contribution_inr), 2),
            "emergency_runway_reserve_inr": runway_reserve,
            "target_weights_pct": weights,
            "target_allocations_inr": allocations_inr,
            "compounding_scenarios": scenarios,
            "quant_telemetry": {
                "benchmark_mode": "SYNTHETIC_EDUCATIONAL_SERIES",
                "trend_sharpe_ratio": trend_metrics["sharpe_ratio"],
                "trend_max_drawdown_pct": trend_metrics["max_drawdown_pct"],
                "var_95_pct": var_metrics["var_95_pct"],
                "var_99_pct": var_metrics["var_99_pct"],
                "expected_shortfall_cvar_pct": var_metrics["expected_shortfall_cvar_pct"],
                "protective_put_price_ref": round(greeks.put_price, 4),
                "protective_put_delta": round(greeks.delta_put, 4),
            },
            "currency_purchasing_power_ref": fx_equiv["equivalents"],
            "fiduciary_guard": {
                "educational_quant_model_only": True,
                "not_investment_advice": True,
                "guaranteed_returns_offered": False,
                "zero_leverage_default": True,
            },
            "accounting": {
                "settled_vs_pipeline_enforced": True,
                "real_settled_revenue_inr": 0.0,
                "paper_simulation_mode": True,
            },
            "security_governor": {
                "status": sec_status,
                "live_broker_execution_allowed": bool(hitl_approved),
                "pending_actions_queue_enforced": True,
            },
        }

    def execute_paper_portfolio_rebalance(
        self,
        *,
        capital_inr: float = 1_000_000.0,
        risk_profile: str = "BALANCED",
        db_path: Path | None = None,
        hitl_approved: bool = False,
    ) -> dict[str, Any]:
        """Persist a hash-chained PAPER_SIMULATION rebalance row strictly isolated from live broker execution."""
        plan = self.analyze_asset_allocation(
            investable_capital_inr=capital_inr,
            horizon_years=10,
            risk_profile=risk_profile,
            monthly_contribution_inr=0.0,
            hitl_approved=hitl_approved,
        )
        resolved_db = Path(db_path) if db_path else self._default_db_path()
        resolved_db.parent.mkdir(parents=True, exist_ok=True)
        now_utc = _utc_now_iso()
        sec_status = plan["security_governor"]["status"]
        weights_json = json.dumps(plan["target_weights_pct"], sort_keys=True)

        with closing(sqlite3.connect(resolved_db)) as conn:
            _ensure_investments_schema(conn)
            prev = conn.execute("SELECT row_hash FROM paper_rebalances ORDER BY id DESC LIMIT 1").fetchone()
            prev_hash = prev[0] if prev else ("0" * 64)
            payload = (
                f"{prev_hash}|PAPER_SIMULATION|{plan['risk_profile']}|{plan['investable_capital_inr']:.2f}|"
                f"{weights_json}|0|{0.0:.2f}|{sec_status}|{now_utc}"
            )
            row_hash = _sha256_bytes(payload.encode())
            cur = conn.execute(
                """
                INSERT INTO paper_rebalances (
                    mode, risk_profile, capital_inr, target_weights_json,
                    live_broker_orders_executed, real_settled_revenue_inr,
                    security_status, prev_hash, row_hash, created_at_utc
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    "PAPER_SIMULATION",
                    plan["risk_profile"],
                    plan["investable_capital_inr"],
                    weights_json,
                    0,
                    0.0,
                    sec_status,
                    prev_hash,
                    row_hash,
                    now_utc,
                ),
            )
            rebalance_id = int(cur.lastrowid or 0)
            _checkpoint(conn)

        chain_ok = self.verify_hash_chain(resolved_db)
        return {
            "version": V18B_VERSION_TAG,
            "rebalance_id": rebalance_id,
            "mode": "PAPER_SIMULATION",
            "live_broker_orders_executed": 0,
            "hash_chain_intact": chain_ok,
            "row_hash": row_hash,
            "plan": plan,
            "accounting": {
                "settled_vs_pipeline_enforced": True,
                "real_settled_revenue_inr": 0.0,
                "paper_allocated_inr": plan["investable_capital_inr"],
            },
            "security_governor": plan["security_governor"],
        }

    def get_overview(self) -> dict[str, Any]:
        """Return complete V18B asset classes, strategies, risk models & default paper allocation."""
        uni = list_full_investment_universe()
        sample_alloc = self.analyze_asset_allocation(
            investable_capital_inr=1_000_000.0,
            horizon_years=10,
            risk_profile="BALANCED",
            monthly_contribution_inr=25_000.0,
            hitl_approved=False,
        )
        return {
            "version": V18B_VERSION_TAG,
            "status": "INVESTMENTS_V18B_READY",
            "generated_at_utc": _utc_now_iso(),
            **uni,
            "fx_rates_inr": DEFAULT_FX_RATES_INR,
            "sample_balanced_allocation": sample_alloc,
            "accounting": {
                "settled_vs_pipeline_enforced": True,
                "real_settled_revenue_inr": 0.0,
            },
            "security_governor": {
                "status": "GATED_PENDING_APPROVAL",
                "live_broker_execution_allowed": False,
                "pending_actions_queue_enforced": True,
            },
        }

    def _populate_sqlite_db(self, db_path: Path, uni: dict[str, Any]) -> None:
        if db_path.exists():
            db_path.unlink()
        db_path.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(db_path)) as conn:
            _ensure_investments_schema(conn)
            conn.execute(
                """
                CREATE TABLE asset_classes_24 (
                    asset_id TEXT PRIMARY KEY,
                    era TEXT NOT NULL,
                    asset_class TEXT NOT NULL,
                    name TEXT NOT NULL,
                    india_global_rails TEXT NOT NULL,
                    liquidity_horizon TEXT NOT NULL,
                    primary_yield_driver TEXT NOT NULL,
                    historical_vol_band_pct TEXT NOT NULL,
                    max_drawdown_risk_pct TEXT NOT NULL,
                    tax_treatment_note TEXT NOT NULL,
                    speculative_guarantee INTEGER NOT NULL,
                    script_slug TEXT NOT NULL
                )
                """
            )
            conn.executemany(
                """
                INSERT INTO asset_classes_24 VALUES (
                    :asset_id, :era, :asset_class, :name, :india_global_rails,
                    :liquidity_horizon, :primary_yield_driver, :historical_vol_band_pct,
                    :max_drawdown_risk_pct, :tax_treatment_note, :spec_int, :script_slug
                )
                """,
                [{**a, "spec_int": 1 if a["speculative_guarantee"] else 0} for a in uni["asset_classes_24"]],
            )
            conn.execute(
                """
                CREATE TABLE strategies_16 (
                    strategy_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    school TEXT NOT NULL,
                    target_horizon_years TEXT NOT NULL,
                    core_formula_or_rule TEXT NOT NULL,
                    primary_edge TEXT NOT NULL,
                    key_failure_mode TEXT NOT NULL
                )
                """
            )
            conn.executemany(
                """
                INSERT INTO strategies_16 VALUES (
                    :strategy_id, :name, :school, :target_horizon_years,
                    :core_formula_or_rule, :primary_edge, :key_failure_mode
                )
                """,
                uni["strategies_16"],
            )
            conn.execute(
                """
                CREATE TABLE risk_models_12 (
                    risk_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    formula TEXT NOT NULL,
                    mitigation_protocol TEXT NOT NULL,
                    hard_guardrail TEXT NOT NULL
                )
                """
            )
            conn.executemany(
                """
                INSERT INTO risk_models_12 VALUES (
                    :risk_id, :name, :category, :formula,
                    :mitigation_protocol, :hard_guardrail
                )
                """,
                uni["risk_models_12"],
            )
            _checkpoint(conn)

    def build_everything(self, output_dir: str | Path = "investments_v18b_suite") -> dict[str, Any]:
        """Materialize 24 asset simulators, WAL SQLite DB, HTML War Room, Blueprint, Dossier & SHA-256 Manifest."""
        raw_out = Path(output_dir)
        out = raw_out.resolve() if raw_out.is_absolute() else (self.repo_root / raw_out).resolve()
        out.mkdir(parents=True, exist_ok=True)
        assets_dir = out / "assets"
        assets_dir.mkdir(parents=True, exist_ok=True)

        uni = list_full_investment_universe()
        asset_scripts: list[str] = []
        for asset in uni["asset_classes_24"]:
            fname = f"{asset['asset_id'].lower().replace('-', '_')}_{asset['script_slug']}.py"
            fp = assets_dir / fname
            fp.write_text(_render_asset_simulator_script(asset), encoding="utf-8")
            asset_scripts.append(str(fp))

        db_path = out / "investments_v18b.db"
        self._populate_sqlite_db(db_path, uni)
        reb = self.execute_paper_portfolio_rebalance(
            capital_inr=1_200_000.0,
            risk_profile="BALANCED",
            db_path=db_path,
            hitl_approved=False,
        )

        blueprint_path = out / "INVESTMENTS_V18B_BLUEPRINT.json"
        blueprint = {
            "version": V18B_VERSION_TAG,
            "generated_at_utc": _utc_now_iso(),
            "totals": uni["totals"],
            "fiduciary_guard": uni["fiduciary_guard"],
            "sample_rebalance_paper": reb,
            "asset_classes_24": uni["asset_classes_24"],
            "strategies_16": uni["strategies_16"],
            "risk_models_12": uni["risk_models_12"],
        }
        blueprint_path.write_text(json.dumps(blueprint, indent=2), encoding="utf-8")

        dossier_lines = [
            f"# {V18B_VERSION_TAG} — GLOBAL INVESTMENTS & FIDUCIARY CAPITAL OS DOSSIER",
            "",
            "## Strict Fiduciary, Cash-Separation & SecurityGovernor Guarantees",
            "- **Educational Quantitative Model Only**: `not_investment_advice = True` and `guaranteed_returns_offered = False`.",
            "- **Reconciled Collected Revenue & Live Broker Isolation**: `real_settled_revenue_inr = 0.0`; all paper portfolios remain strictly in `PAPER_SIMULATION` with `live_broker_orders_executed = 0`.",
            "- **SecurityGovernor HITL Firewall**: `GATED_PENDING_APPROVAL` mandatory prior to real broker/bank transfers.",
            "",
            "## 24 Past / Present / Future Asset Classes",
            "| ID | Era | Asset Class | Name | Liquidity | Vol Band |",
            "|---|---|---|---|---|---|",
        ]
        for a in uni["asset_classes_24"]:
            dossier_lines.append(
                f"| {a['asset_id']} | {a['era']} | {a['asset_class']} | {a['name']} | {a['liquidity_horizon']} | {a['historical_vol_band_pct']} |"
            )
        dossier_lines.extend(
            [
                "",
                "## 16 Portfolio Strategies & 12 Risk Laws",
                "| ID | Name | School | Core Rule |",
                "|---|---|---|---|",
            ]
        )
        for s in uni["strategies_16"]:
            dossier_lines.append(f"| {s['strategy_id']} | {s['name']} | {s['school']} | {s['core_formula_or_rule']} |")
        dossier_path = out / "INVESTMENTS_V18B_DOSSIER.md"
        dossier_path.write_text("\n".join(dossier_lines), encoding="utf-8")

        html_path = out / "index.html"
        html_path.write_text(render_investments_v18b_html(), encoding="utf-8")

        artifact_hashes: dict[str, str] = {
            "INVESTMENTS_V18B_BLUEPRINT.json": _sha256_file(blueprint_path),
            "INVESTMENTS_V18B_DOSSIER.md": _sha256_file(dossier_path),
            "index.html": _sha256_file(html_path),
            "investments_v18b.db": _sha256_file(db_path),
        }
        for sp in sorted(asset_scripts):
            p = Path(sp)
            artifact_hashes[f"assets/{p.name}"] = _sha256_file(p)

        manifest_body = {
            "version": V18B_VERSION_TAG,
            "status": "INVESTMENTS_V18B_COMPLETE",
            "output_dir": str(out),
            "asset_classes_count": len(ASSET_CLASSES_24),
            "strategies_count": len(INVESTMENT_STRATEGIES_16),
            "risk_models_count": len(FINANCIAL_RISK_MODELS_12),
            "asset_scripts_count": len(asset_scripts),
            "real_settled_revenue_inr": reb["accounting"]["real_settled_revenue_inr"],
            "hash_chain_intact": reb["hash_chain_intact"],
            "zero_speculative_guarantees": True,
            "artifact_hashes": artifact_hashes,
        }
        manifest_body["manifest_sha256"] = _sha256_bytes(json.dumps(manifest_body, sort_keys=True).encode())
        manifest_path = out / "INVESTMENTS_V18B_MANIFEST.json"
        manifest_path.write_text(json.dumps(manifest_body, indent=2), encoding="utf-8")
        return manifest_body


__all__ = [
    "V18B_VERSION_TAG",
    "InvestmentsV18BEngine",
    "render_investments_v18b_html",
]
