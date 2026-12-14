"""Daily Treasury, Double-Entry Ledger, War Room & Build-Everything Engine (ADR-0020 / V14B)."""

from __future__ import annotations

import hashlib
import html
import json
import sqlite3
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from omniverse.daily_treasury_outcomes.catalog import (
    INCOMES_EVOLUTION_18,
    OUTCOMES_MATRIX_18,
    list_all_global_incomes_and_outcomes,
)
from omniverse.global_money.calculator import (
    PROFIT_LADDER_LEVELS,
    DailyProfitCalculator,
)
from omniverse.global_money.tax_fx import (
    DEFAULT_FX_RATES_INR,
    calculate_corporate_tax_115baa,
    calculate_india_new_regime_tax,
    calculate_section_44ada_tax,
    check_gst_requirement,
    compare_currency_purchasing_power,
)
from omniverse.global_money.universe_and_geo import GLOBAL_MONEY_UNIVERSE

REPO_ROOT = Path(__file__).resolve().parents[3]
V14B_VERSION_TAG = "V14,000,000,000.0-GLOBAL-INCOMES-OUTCOMES-DAILY-TREASURY-OMNIVERSE"

_VALID_ENTRY_TYPES = frozenset(
    {
        "SETTLED_INCOME",
        "SANDBOX_SIMULATION",
        "PIPELINE_QUOTE",
        "OPERATING_EXPENSE",
        "TAX_ESCROW",
        "CLIENT_OUTCOME_PAYOUT",
    }
)


def _utc_now_iso() -> str:
    return datetime.now(tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _ensure_ledger_schema(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS treasury_ledger (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cadence_date TEXT NOT NULL,
            entry_type TEXT NOT NULL,
            accounting_bucket TEXT NOT NULL,
            is_sandbox INTEGER NOT NULL,
            debit_account TEXT NOT NULL,
            credit_account TEXT NOT NULL,
            amount_inr REAL NOT NULL CHECK (amount_inr > 0),
            description TEXT NOT NULL,
            bank_reference TEXT NOT NULL,
            prev_hash TEXT NOT NULL,
            row_hash TEXT NOT NULL,
            created_at_utc TEXT NOT NULL
        )
        """
    )


def _render_income_script_source(inc: dict[str, Any]) -> str:
    aid = inc["archetype_id"]
    slug = inc["script_slug"]
    title = inc["title"]
    era = inc["era"]
    days = int(inc["working_capital_cycle_days"])
    auto_pct = int(inc["automation_readiness_pct"])
    return f'''"""Executable Unit-Economics & Outcome Simulator for {aid}: {title} ({era})."""

from __future__ import annotations

import json
import sys

ARCHETYPE = {json.dumps(inc, indent=4)}


def simulate_daily_target(*, target_daily_net_inr: float = 5000.0, gross_margin_pct: float = 75.0) -> dict:
    """Compute required daily gross billings and working-capital buffer strictly in SANDBOX mode."""
    if target_daily_net_inr <= 0.0:
        raise ValueError("target_daily_net_inr must be strictly positive")
    margin = max(0.05, min(0.98, gross_margin_pct / 100.0))
    required_daily_gross = round(target_daily_net_inr / margin, 2)
    wc_buffer_inr = round(required_daily_gross * {days}, 2)
    return {{
        "archetype_id": "{aid}",
        "script_slug": "{slug}",
        "era": "{era}",
        "mode": "SANDBOX_SIMULATION",
        "real_settled_revenue_inr": 0.0,
        "target_daily_net_inr": round(target_daily_net_inr, 2),
        "required_daily_gross_inr": required_daily_gross,
        "working_capital_cycle_days": {days},
        "working_capital_buffer_inr": wc_buffer_inr,
        "automation_readiness_pct": {auto_pct},
        "speculative_guarantee": False,
    }}


if __name__ == "__main__":
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
    print(json.dumps(simulate_daily_target(target_daily_net_inr=target), indent=2))
'''


def render_daily_treasury_html() -> str:
    """Render the interactive V14B /daily-treasury War Room HTML page."""
    catalog = list_all_global_incomes_and_outcomes()
    incomes = catalog["incomes_evolution_18"]
    outcomes = catalog["outcomes_matrix_18"]
    mechanisms = catalog["global_money_universe_74"]
    ladder = catalog["profit_ladder_11"]

    income_rows = "\n".join(
        (
            f"<tr><td><code>{html.escape(i['archetype_id'])}</code></td>"
            f"<td><span class='badge era-{html.escape(i['era'].lower())}'>{html.escape(i['era'])}</span></td>"
            f"<td>{html.escape(i['era_window'])}</td>"
            f"<td><strong>{html.escape(i['title'])}</strong></td>"
            f"<td>{html.escape(i['settlement_rail'])}</td>"
            f"<td>{html.escape(i['typical_gross_margin_band_pct'])}</td>"
            f"<td>{int(i['working_capital_cycle_days'])}d</td>"
            f"<td>{int(i['automation_readiness_pct'])}%</td></tr>"
        )
        for i in incomes
    )

    outcome_rows = "\n".join(
        (
            f"<tr><td><code>{html.escape(o['outcome_id'])}</code></td>"
            f"<td><span class='badge era-{html.escape(o['era'].lower())}'>{html.escape(o['era'])}</span></td>"
            f"<td><code>{html.escape(o['financial_impact_direction'])}</code></td>"
            f"<td><strong>{html.escape(o['title'])}</strong></td>"
            f"<td><code>{html.escape(o['quantified_formula'])}</code></td>"
            f"<td>{html.escape(o['target_benchmark'])}</td></tr>"
        )
        for o in outcomes
    )

    ladder_rows = "\n".join(
        (
            f"<tr><td>L{int(lvl['level'])}</td>"
            f"<td><strong>{html.escape(lvl['label'])}</strong></td>"
            f"<td>INR {lvl['daily_net_profit_inr']:,.0f}/day</td>"
            f"<td>INR {lvl['monthly_30d_equivalent_inr']:,.0f}/mo</td>"
            f"<td>INR {lvl['annual_365d_equivalent_inr']:,.0f}/yr</td>"
            f"<td>${lvl['usd_per_day_ref']:,.2f}/day</td></tr>"
        )
        for lvl in ladder
    )

    mech_preview = "\n".join(
        (
            f"<tr><td><code>{html.escape(m['mechanism_id'])}</code></td>"
            f"<td>{html.escape(m['universe'])}</td>"
            f"<td>{html.escape(m['name'])}</td>"
            f"<td>{html.escape(m['gross_margin_band_pct'])}</td>"
            f"<td>{int(m['automation_potential_pct'])}%</td></tr>"
        )
        for m in mechanisms[:18]
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>OMEGA V14B — Global Incomes, Outcomes &amp; Daily Treasury OS</title>
  <style>
    :root {{
      --bg: #070b14;
      --panel: #101727;
      --border: #1e293b;
      --text: #e2e8f0;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --green: #10b981;
      --amber: #f59e0b;
      --rose: #f43f5e;
    }}
    body {{
      margin: 0; font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      background: var(--bg); color: var(--text); padding: 24px; line-height: 1.5;
    }}
    .wrap {{ max-width: 1360px; margin: 0 auto; }}
    .hero {{
      background: linear-gradient(135deg, #0f172a, #172554);
      border: 1px solid #334155; border-radius: 14px; padding: 24px; margin-bottom: 20px;
    }}
    h1 {{ margin: 0 0 8px 0; font-size: 1.7rem; color: #f8fafc; }}
    .sub {{ color: var(--muted); font-size: 0.95rem; }}
    .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 14px; margin: 18px 0; }}
    .card {{ background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 16px; }}
    .kpi-val {{ font-size: 1.45rem; font-weight: 700; color: var(--accent); }}
    .kpi-val.zero {{ color: var(--green); }}
    .kpi-val.warn {{ color: var(--amber); }}
    .kpi-lbl {{ font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); }}
    .panel {{ background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 18px; margin-bottom: 18px; overflow-x: auto; }}
    h2 {{ margin: 0 0 12px 0; font-size: 1.15rem; color: #f1f5f9; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.87rem; }}
    th, td {{ text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--border); }}
    th {{ color: var(--muted); font-weight: 600; }}
    code {{ background: #0b1220; padding: 2px 6px; border-radius: 5px; color: #7dd3fc; font-size: 0.82rem; }}
    .badge {{ padding: 2px 8px; border-radius: 999px; font-size: 0.74rem; font-weight: 700; }}
    .era-past {{ background: #334155; color: #e2e8f0; }}
    .era-present {{ background: #065f46; color: #6ee7b7; }}
    .era-future {{ background: #1e3a8a; color: #93c5fd; }}
    .planner-row {{ display: flex; gap: 12px; flex-wrap: wrap; align-items: center; margin-bottom: 12px; }}
    input, button {{
      background: #0b1220; color: var(--text); border: 1px solid #334155;
      border-radius: 8px; padding: 9px 14px; font-size: 0.92rem;
    }}
    button {{ background: #0284c7; border-color: #0ea5e9; font-weight: 600; cursor: pointer; }}
    pre {{ background: #050811; border: 1px solid var(--border); border-radius: 10px; padding: 14px; overflow-x: auto; font-size: 0.82rem; }}
  </style>
</head>
<body>
<div class="wrap">
  <div class="hero">
    <h1>PROJECT OMEGA V14B — Global Incomes, Outcomes (Past/Present/Future) &amp; Daily Treasury OS</h1>
    <div class="sub">
      <code>{html.escape(V14B_VERSION_TAG)}</code> | Strict Cash Isolation: <strong>Reconciled Collected Revenue = INR 0.00</strong> until verified bank settlement |
      <strong>SecurityGovernor + PendingActionsQueue HITL Gated</strong> | Zero Speculative Guarantees
    </div>
  </div>

  <div class="kpis">
    <div class="card"><div class="kpi-lbl">Income Era Archetypes</div><div class="kpi-val">18 (6 Past / 6 Present / 6 Future)</div></div>
    <div class="card"><div class="kpi-lbl">Outcome &amp; Leakage Matrix</div><div class="kpi-val">18 (Cost Cuts + Client ROI)</div></div>
    <div class="card"><div class="kpi-lbl">Global Money Mechanisms</div><div class="kpi-val">{len(mechanisms)} Verified Non-Speculative</div></div>
    <div class="card"><div class="kpi-lbl">Reconciled Collected Cash</div><div class="kpi-val zero">INR 0.00 (Isolated)</div></div>
    <div class="card"><div class="kpi-lbl">SecurityGovernor Status</div><div class="kpi-val warn">GATED_PENDING_APPROVAL</div></div>
  </div>

  <div class="panel">
    <h2>Interactive Daily Money Execution Simulator (Pipeline Target vs Cash Discipline)</h2>
    <div class="planner-row">
      <label for="targetDaily">Daily Net Target (INR):</label>
      <input id="targetDaily" type="number" value="5000" min="1" step="500" />
      <button onclick="computeDailyPlan()">Simulate Daily Playbook</button>
      <a href="/api/v1/daily-treasury/overview" style="color:#38bdf8">JSON Overview</a>
      <a href="/nexus" style="color:#38bdf8">Sovereign Nexus</a>
    </div>
    <pre id="planOut">Click "Simulate Daily Playbook" or call GET /api/v1/daily-treasury/daily-plan?target_daily_inr=5000</pre>
  </div>

  <div class="panel">
    <h2>11-Level Profit Ladder (INR 1/day to INR 1,00,000/day)</h2>
    <table><thead><tr><th>Level</th><th>Label</th><th>Daily Target</th><th>30-Day Eq</th><th>365-Day Eq</th><th>USD/Day Ref</th></tr></thead>
    <tbody>{ladder_rows}</tbody></table>
  </div>

  <div class="panel">
    <h2>18 Past / Present / Future Income Archetypes</h2>
    <table><thead><tr><th>ID</th><th>Era</th><th>Window</th><th>Title</th><th>Settlement Rail</th><th>Gross Margin</th><th>Cycle</th><th>Automation</th></tr></thead>
    <tbody>{income_rows}</tbody></table>
  </div>

  <div class="panel">
    <h2>18 Past / Present / Future Outcomes &amp; Leakage Controls</h2>
    <table><thead><tr><th>ID</th><th>Era</th><th>Direction</th><th>Title</th><th>Quantified Formula</th><th>Benchmark</th></tr></thead>
    <tbody>{outcome_rows}</tbody></table>
  </div>

  <div class="panel">
    <h2>Sample of 74 Non-Speculative Global Money Mechanisms (Top 18 Shown)</h2>
    <table><thead><tr><th>ID</th><th>Universe</th><th>Mechanism</th><th>Gross Margin</th><th>Automation Potential</th></tr></thead>
    <tbody>{mech_preview}</tbody></table>
  </div>
</div>
<script>
async function computeDailyPlan() {{
  const val = Number(document.getElementById('targetDaily').value || 5000);
  const out = document.getElementById('planOut');
  out.textContent = 'Querying /api/v1/daily-treasury/daily-plan...';
  try {{
    const res = await fetch('/api/v1/daily-treasury/daily-plan?target_daily_inr=' + encodeURIComponent(val));
    const data = await res.json();
    out.textContent = JSON.stringify(data, null, 2);
  }} catch (err) {{
    out.textContent = 'Error: ' + err;
  }}
}}
</script>
</body>
</html>
"""


class DailyTreasuryOutcomesEngine:
    """Reality-grounded Daily Income, Outcome, Double-Entry Ledger & Build-Everything Orchestrator (V14B)."""

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (repo_root or REPO_ROOT).resolve()

    def record_ledger_event(
        self,
        *,
        db_path: Path,
        entry_type: str,
        description: str,
        amount_inr: float,
        is_sandbox: bool = True,
        cadence_date: str | None = None,
        bank_reference: str = "",
    ) -> dict[str, Any]:
        """Record a hash-chained double-entry ledger event enforcing strict cash vs sandbox/pipeline separation."""
        norm_type = entry_type.strip().upper()
        if norm_type not in _VALID_ENTRY_TYPES:
            raise ValueError(f"Unsupported entry_type: {entry_type}")
        if float(amount_inr) <= 0.0:
            raise ValueError("amount_inr must be strictly positive (> 0.0)")
        if norm_type == "SETTLED_INCOME" and not is_sandbox and not bank_reference.strip():
            raise ValueError("Non-sandbox SETTLED_INCOME requires a verified bank_reference")

        # Strict isolation invariant: sandbox or pipeline quotes never count as Reconciled Collected Revenue.
        if is_sandbox:
            accounting_bucket = "SANDBOX_SIMULATION"
        elif norm_type == "PIPELINE_QUOTE":
            accounting_bucket = "PIPELINE_VALUE"
        elif norm_type == "SETTLED_INCOME":
            accounting_bucket = "RECONCILED_COLLECTED_REVENUE"
        else:
            accounting_bucket = norm_type

        if norm_type in {"SETTLED_INCOME", "SANDBOX_SIMULATION", "PIPELINE_QUOTE"}:
            debit_acct = f"{accounting_bucket}:TREASURY_ASSET"
            credit_acct = f"{accounting_bucket}:OPERATING_REVENUE"
        else:
            debit_acct = f"{accounting_bucket}:OUTFLOW_RESERVE"
            credit_acct = f"{accounting_bucket}:TREASURY_ASSET"

        c_date = cadence_date or datetime.now(tz=UTC).strftime("%Y-%m-%d")
        now_utc = _utc_now_iso()
        resolved_db = Path(db_path)
        resolved_db.parent.mkdir(parents=True, exist_ok=True)

        with closing(sqlite3.connect(resolved_db)) as conn:
            _ensure_ledger_schema(conn)
            prev = conn.execute("SELECT row_hash FROM treasury_ledger ORDER BY id DESC LIMIT 1").fetchone()
            prev_hash = prev[0] if prev else ("0" * 64)
            payload = f"{prev_hash}|{c_date}|{norm_type}|{accounting_bucket}|{int(bool(is_sandbox))}|{round(float(amount_inr), 2)}|{description}|{bank_reference}|{now_utc}"
            row_hash = _sha256_bytes(payload.encode())
            cur = conn.execute(
                """
                INSERT INTO treasury_ledger (
                    cadence_date, entry_type, accounting_bucket, is_sandbox,
                    debit_account, credit_account, amount_inr, description,
                    bank_reference, prev_hash, row_hash, created_at_utc
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    c_date,
                    norm_type,
                    accounting_bucket,
                    1 if is_sandbox else 0,
                    debit_acct,
                    credit_acct,
                    round(float(amount_inr), 2),
                    description,
                    bank_reference,
                    prev_hash,
                    row_hash,
                    now_utc,
                ),
            )
            conn.commit()
            row_id = int(cur.lastrowid or 0)

        return {
            "id": row_id,
            "cadence_date": c_date,
            "entry_type": norm_type,
            "accounting_bucket": accounting_bucket,
            "is_sandbox": bool(is_sandbox),
            "debit_account": debit_acct,
            "credit_account": credit_acct,
            "amount_inr": round(float(amount_inr), 2),
            "prev_hash": prev_hash,
            "row_hash": row_hash,
        }

    def summarize_ledger(self, *, db_path: Path) -> dict[str, Any]:
        """Aggregate strict Reconciled Collected Revenue separately from Pipeline Value and Sandbox runs."""
        if not Path(db_path).is_file():
            return {
                "real_settled_revenue_inr": 0.0,
                "pipeline_value_inr": 0.0,
                "sandbox_gross_inr": 0.0,
                "sandbox_outflow_inr": 0.0,
                "sandbox_net_inr": 0.0,
                "sandbox_pipeline_inr": 0.0,
                "row_count": 0,
                "settled_vs_pipeline_enforced": True,
            }
        with closing(sqlite3.connect(db_path)) as conn:
            _ensure_ledger_schema(conn)
            rows = conn.execute(
                "SELECT entry_type, accounting_bucket, is_sandbox, amount_inr FROM treasury_ledger"
            ).fetchall()

        real_settled = 0.0
        pipeline_val = 0.0
        sandbox_gross = 0.0
        sandbox_outflow = 0.0
        sandbox_pipeline = 0.0
        for e_type, bucket, is_sbx, amt in rows:
            val = float(amt)
            if int(is_sbx) == 0:
                if bucket == "RECONCILED_COLLECTED_REVENUE":
                    real_settled += val
                elif bucket == "PIPELINE_VALUE":
                    pipeline_val += val
            else:
                if e_type == "PIPELINE_QUOTE":
                    sandbox_pipeline += val
                elif e_type in {"OPERATING_EXPENSE", "TAX_ESCROW", "CLIENT_OUTCOME_PAYOUT"}:
                    sandbox_outflow += val
                else:
                    sandbox_gross += val

        return {
            "real_settled_revenue_inr": round(real_settled, 2),
            "pipeline_value_inr": round(pipeline_val, 2),
            "sandbox_gross_inr": round(sandbox_gross, 2),
            "sandbox_outflow_inr": round(sandbox_outflow, 2),
            "sandbox_net_inr": round(max(0.0, sandbox_gross - sandbox_outflow), 2),
            "sandbox_pipeline_inr": round(sandbox_pipeline, 2),
            "row_count": len(rows),
            "settled_vs_pipeline_enforced": True,
        }

    def build_daily_money_execution_plan(
        self,
        *,
        target_daily_inr: float = 5_000.0,
        hitl_approved: bool = False,
    ) -> dict[str, Any]:
        """Build a concrete, non-speculative daily execution plan & tax/FX brief for any INR daily profit target."""
        daily_target = float(target_daily_inr)
        if daily_target <= 0.0:
            raise ValueError("target_daily_inr must be strictly positive")

        annual_equiv = round(daily_target * 365.0, 2)
        monthly_equiv = round(daily_target * 30.0, 2)

        nearest_ladder = min(
            PROFIT_LADDER_LEVELS,
            key=lambda lvl: abs(lvl.daily_net_profit_inr - daily_target),
        )
        solved_levels = DailyProfitCalculator().solve_all_11_levels(
            offer_name="B2B AI & Cloud Outcome Retainer",
            selling_price_inr=25_000.0,
            variable_cost_per_unit_inr=2_500.0,
            monthly_fixed_expenses_inr=10_000.0,
            cac_inr=1_500.0,
            tax_mode="NEW_REGIME",
        )
        matched_unit_plan = next(
            (p for p in solved_levels if p.level == nearest_ladder.level),
            solved_levels[-1],
        )

        # Rank non-speculative Global Money mechanisms by automation potential descending.
        non_spec = [m for m in GLOBAL_MONEY_UNIVERSE if not m.is_speculative_guaranteed]
        top_mechs = sorted(
            non_spec,
            key=lambda m: (int(m.automation_potential_pct), m.mechanism_id),
            reverse=True,
        )[:10]

        recommended_mechs = [
            {
                "mechanism_id": m.mechanism_id,
                "name": m.name,
                "universe": m.universe.value if hasattr(m.universe, "value") else str(m.universe),
                "who_pays": m.who_pays,
                "what_is_sold": m.what_is_sold,
                "gross_margin_band_pct": m.gross_margin_band_pct,
                "automation_potential_pct": int(m.automation_potential_pct),
            }
            for m in top_mechs
        ]

        tax_44ada = calculate_section_44ada_tax(gross_receipts_inr=annual_equiv, digital_receipts_pct=100.0)
        tax_new = calculate_india_new_regime_tax(annual_equiv, is_salaried=False)
        tax_115baa = calculate_corporate_tax_115baa(profit_before_tax_inr=annual_equiv)
        gst_export = check_gst_requirement(annual_turnover_inr=annual_equiv, supply_type="SERVICES", is_export=True)
        fx_ppp = compare_currency_purchasing_power(amount_inr=daily_target)

        daily_steps = [
            {
                "step": 1,
                "window": "09:00 - 10:30",
                "phase": "OUTCOME_DISCOVERY",
                "action": "Select 5 high-ICP B2B accounts and quantify verified cost, cloud, or DSO leakage before pitching.",
                "hitl_required": False,
            },
            {
                "step": 2,
                "window": "10:30 - 14:30",
                "phase": "DELIVERABLE_SHIPPING",
                "action": "Build or upgrade reusable software/automation module (>75% gross margin, SHA-256 tested).",
                "hitl_required": False,
            },
            {
                "step": 3,
                "window": "14:30 - 16:00",
                "phase": "TAX_FX_GST_HYGIENE",
                "action": "Enforce 50% upfront milestone or prepaid billing (DSO <= 14d), 0% GST Export LUT compliance, and separate 25% tax escrow.",
                "hitl_required": False,
            },
            {
                "step": 4,
                "window": "16:00 - 17:30",
                "phase": "OUTBOUND_AND_CHECKOUT",
                "action": "Stage client proposals, Razorpay/Wise/Stripe payment links, and outreach messages in PendingActionsQueue for HITL review.",
                "hitl_required": True,
            },
            {
                "step": 5,
                "window": "17:30 - 18:30",
                "phase": "TREASURY_RECONCILIATION",
                "action": "Reconcile strictly bank-settled cash separately from unpaid Pipeline Value; sweep idle reserve only into regulated bank sweep / T-Bills.",
                "hitl_required": True,
            },
            {
                "step": 6,
                "window": "18:30 - 19:00",
                "phase": "COMPOUNDING_RETROSPECTIVE",
                "action": "Audit client payback telemetry (< 60 days) and turn today's custom fix into tomorrow's reusable SaaS asset.",
                "hitl_required": False,
            },
        ]

        return {
            "version": V14B_VERSION_TAG,
            "target_daily_inr": round(daily_target, 2),
            "nearest_profit_ladder_level": nearest_ladder.to_dict(),
            "reference_unit_economics_solution": {
                "offer_name": matched_unit_plan.offer_name,
                "required_monthly_units": matched_unit_plan.required_monthly_units,
                "required_monthly_revenue_inr": matched_unit_plan.required_monthly_revenue_inr,
                "required_working_capital_inr": matched_unit_plan.required_working_capital_inr,
                "estimated_monthly_tax_inr": matched_unit_plan.estimated_monthly_tax_inr,
            },
            "daily_action_steps": daily_steps,
            "recommended_high_margin_mechanisms": recommended_mechs,
            "tax_and_fx_brief": {
                "section_44ada": tax_44ada,
                "new_regime_individual": tax_new,
                "corporate_115baa": tax_115baa,
                "gst_export_lut": gst_export,
                "currency_purchasing_power": fx_ppp,
            },
            "accounting": {
                "settled_vs_pipeline_enforced": True,
                "real_settled_revenue_inr": 0.0,
                "projected_pipeline_daily_target_inr": round(daily_target, 2),
                "projected_monthly_30d_target_inr": monthly_equiv,
                "annualized_365d_pipeline_target_inr": annual_equiv,
                "warning": "Projections are planning targets, NOT bank-settled cash.",
            },
            "security_governor": {
                "status": "HITL_APPROVED" if hitl_approved else "GATED_PENDING_APPROVAL",
                "live_outreach_or_payout_allowed": bool(hitl_approved),
                "pending_actions_queue_enforced": True,
                "speculative_guarantees_forbidden": True,
            },
        }

    def run_daily_operating_cycle(
        self,
        *,
        target_daily_inr: float = 5_000.0,
        hitl_approved: bool = False,
        ledger_db_path: Path | None = None,
        cadence_date: str | None = None,
    ) -> dict[str, Any]:
        """Run a full daily treasury sandbox verification cycle without ever fabricating settled bank cash."""
        plan = self.build_daily_money_execution_plan(
            target_daily_inr=target_daily_inr,
            hitl_approved=hitl_approved,
        )
        db_target = Path(ledger_db_path) if ledger_db_path else (self.repo_root / "daily_treasury_suite" / "daily_treasury.db")
        c_date = cadence_date or datetime.now(tz=UTC).strftime("%Y-%m-%d")

        # Strict SANDBOX_SIMULATION inflows & outflows demonstrating full double-entry arithmetic.
        self.record_ledger_event(
            db_path=db_target,
            entry_type="SANDBOX_SIMULATION",
            description="Sandbox simulated B2B retainer invoice settlement verification",
            amount_inr=25_000.0,
            is_sandbox=True,
            cadence_date=c_date,
        )
        self.record_ledger_event(
            db_path=db_target,
            entry_type="OPERATING_EXPENSE",
            description="Sandbox simulated OmniRoute inference & cloud unit cost",
            amount_inr=2_500.0,
            is_sandbox=True,
            cadence_date=c_date,
        )
        self.record_ledger_event(
            db_path=db_target,
            entry_type="TAX_ESCROW",
            description="Sandbox simulated Section 44ADA advance tax escrow allocation",
            amount_inr=4_500.0,
            is_sandbox=True,
            cadence_date=c_date,
        )
        self.record_ledger_event(
            db_path=db_target,
            entry_type="PIPELINE_QUOTE",
            description="Sandbox simulated enterprise proposal queued pending HITL approval",
            amount_inr=75_000.0,
            is_sandbox=True,
            cadence_date=c_date,
        )

        summary = self.summarize_ledger(db_path=db_target)
        return {
            "version": V14B_VERSION_TAG,
            "cadence_date": c_date,
            "ledger_db_path": str(db_target),
            "plan": plan,
            "accounting": {
                "real_settled_revenue_inr": summary["real_settled_revenue_inr"],
                "pipeline_value_inr": summary["pipeline_value_inr"],
                "settled_vs_pipeline_enforced": True,
            },
            "sandbox_verification": {
                "mode": "SANDBOX_SIMULATION",
                "sandbox_gross_inr": summary["sandbox_gross_inr"],
                "sandbox_outflow_inr": summary["sandbox_outflow_inr"],
                "sandbox_net_inr": summary["sandbox_net_inr"],
                "sandbox_pipeline_inr": summary["sandbox_pipeline_inr"],
                "ledger_rows_count": summary["row_count"],
            },
            "security_governor": plan["security_governor"],
        }

    def get_overview(self) -> dict[str, Any]:
        """Return complete V14B Incomes, Outcomes & Daily Treasury control-plane overview."""
        catalog = list_all_global_incomes_and_outcomes()
        default_plan = self.build_daily_money_execution_plan(target_daily_inr=5_000.0, hitl_approved=False)
        return {
            "version": V14B_VERSION_TAG,
            "status": "READY",
            "totals": catalog["totals"],
            "incomes_evolution_18": catalog["incomes_evolution_18"],
            "outcomes_matrix_18": catalog["outcomes_matrix_18"],
            "profit_ladder_11": catalog["profit_ladder_11"],
            "fx_rates_inr": DEFAULT_FX_RATES_INR,
            "default_daily_plan": default_plan,
            "accounting": {
                "real_settled_revenue_inr": 0.0,
                "settled_vs_pipeline_enforced": True,
            },
            "security_governor": {
                "status": "GATED_PENDING_APPROVAL",
                "pending_actions_queue_enforced": True,
                "live_outreach_or_payout_allowed": False,
            },
        }

    def _populate_sqlite_db(self, db_path: Path, catalog: dict[str, Any]) -> None:
        if db_path.exists():
            db_path.unlink()
        db_path.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(db_path)) as conn:
            conn.execute(
                """
                CREATE TABLE incomes_evolution_18 (
                    archetype_id TEXT PRIMARY KEY,
                    era TEXT NOT NULL,
                    era_window TEXT NOT NULL,
                    title TEXT NOT NULL,
                    settlement_rail TEXT NOT NULL,
                    value_exchanged TEXT NOT NULL,
                    unit_economics_lever TEXT NOT NULL,
                    working_capital_cycle_days INTEGER NOT NULL,
                    typical_gross_margin_band_pct TEXT NOT NULL,
                    automation_readiness_pct INTEGER NOT NULL,
                    daily_repeatability_score INTEGER NOT NULL,
                    speculative_guarantee INTEGER NOT NULL,
                    script_slug TEXT NOT NULL
                )
                """
            )
            conn.executemany(
                """
                INSERT INTO incomes_evolution_18 VALUES (
                    :archetype_id, :era, :era_window, :title, :settlement_rail,
                    :value_exchanged, :unit_economics_lever, :working_capital_cycle_days,
                    :typical_gross_margin_band_pct, :automation_readiness_pct,
                    :daily_repeatability_score, :speculative_guarantee_int, :script_slug
                )
                """,
                [
                    {**i, "speculative_guarantee_int": 1 if i["speculative_guarantee"] else 0}
                    for i in catalog["incomes_evolution_18"]
                ],
            )

            conn.execute(
                """
                CREATE TABLE outcomes_18 (
                    outcome_id TEXT PRIMARY KEY,
                    era TEXT NOT NULL,
                    category TEXT NOT NULL,
                    financial_impact_direction TEXT NOT NULL,
                    title TEXT NOT NULL,
                    quantified_formula TEXT NOT NULL,
                    mitigation_or_proof_protocol TEXT NOT NULL,
                    daily_monitoring_metric TEXT NOT NULL,
                    target_benchmark TEXT NOT NULL
                )
                """
            )
            conn.executemany(
                """
                INSERT INTO outcomes_18 VALUES (
                    :outcome_id, :era, :category, :financial_impact_direction,
                    :title, :quantified_formula, :mitigation_or_proof_protocol,
                    :daily_monitoring_metric, :target_benchmark
                )
                """,
                catalog["outcomes_matrix_18"],
            )

            conn.execute(
                """
                CREATE TABLE global_money_universe_74 (
                    mechanism_id TEXT PRIMARY KEY,
                    universe TEXT NOT NULL,
                    name TEXT NOT NULL,
                    who_pays TEXT NOT NULL,
                    what_is_sold TEXT NOT NULL,
                    value_created TEXT NOT NULL,
                    how_money_reaches_owner TEXT NOT NULL,
                    startup_capital_band_inr TEXT NOT NULL,
                    gross_margin_band_pct TEXT NOT NULL,
                    automation_potential_pct INTEGER NOT NULL,
                    is_speculative_guaranteed INTEGER NOT NULL
                )
                """
            )
            conn.executemany(
                """
                INSERT INTO global_money_universe_74 VALUES (
                    :mechanism_id, :universe, :name, :who_pays, :what_is_sold,
                    :value_created, :how_money_reaches_owner, :startup_capital_band_inr,
                    :gross_margin_band_pct, :automation_potential_pct, :is_spec_int
                )
                """,
                [
                    {**m, "is_spec_int": 1 if m["is_speculative_guaranteed"] else 0}
                    for m in catalog["global_money_universe_74"]
                ],
            )

            conn.execute(
                """
                CREATE TABLE profit_ladder_11 (
                    level INTEGER PRIMARY KEY,
                    label TEXT NOT NULL,
                    daily_net_profit_inr REAL NOT NULL,
                    monthly_30d_equivalent_inr REAL NOT NULL,
                    annual_365d_equivalent_inr REAL NOT NULL,
                    usd_per_day_ref REAL NOT NULL
                )
                """
            )
            conn.executemany(
                """
                INSERT INTO profit_ladder_11 VALUES (
                    :level, :label, :daily_net_profit_inr,
                    :monthly_30d_equivalent_inr, :annual_365d_equivalent_inr, :usd_per_day_ref
                )
                """,
                catalog["profit_ladder_11"],
            )
            _ensure_ledger_schema(conn)
            conn.commit()

    def build_everything(self, output_dir: str | Path = "daily_treasury_suite") -> dict[str, Any]:
        """Materialize 18 runnable income modules, SQLite DB, HTML War Room, Blueprint, Dossier & SHA-256 Manifest."""
        raw_out = Path(output_dir)
        out = raw_out.resolve() if raw_out.is_absolute() else (self.repo_root / raw_out).resolve()
        out.mkdir(parents=True, exist_ok=True)
        incomes_dir = out / "incomes"
        incomes_dir.mkdir(parents=True, exist_ok=True)

        catalog = list_all_global_incomes_and_outcomes()
        generated_scripts: list[str] = []
        for inc in catalog["incomes_evolution_18"]:
            fname = f"{inc['archetype_id'].lower().replace('-', '_')}_{inc['script_slug']}.py"
            fp = incomes_dir / fname
            fp.write_text(_render_income_script_source(inc), encoding="utf-8")
            generated_scripts.append(str(fp))

        db_path = out / "daily_treasury.db"
        self._populate_sqlite_db(db_path, catalog)
        cycle_res = self.run_daily_operating_cycle(
            target_daily_inr=5_000.0,
            hitl_approved=False,
            ledger_db_path=db_path,
        )

        blueprint_path = out / "DAILY_TREASURY_BLUEPRINT.json"
        blueprint_payload = {
            "version": V14B_VERSION_TAG,
            "generated_at_utc": _utc_now_iso(),
            "totals": catalog["totals"],
            "accounting_invariants": {
                "real_settled_revenue_inr": 0.0,
                "settled_vs_pipeline_enforced": True,
                "sandbox_verification": cycle_res["sandbox_verification"],
            },
            "daily_plan_5k_inr": cycle_res["plan"],
            "daily_plan_100k_inr": self.build_daily_money_execution_plan(target_daily_inr=100_000.0, hitl_approved=False),
            "incomes_evolution_18": catalog["incomes_evolution_18"],
            "outcomes_matrix_18": catalog["outcomes_matrix_18"],
            "global_money_universe_74": catalog["global_money_universe_74"],
            "profit_ladder_11": catalog["profit_ladder_11"],
        }
        blueprint_path.write_text(json.dumps(blueprint_payload, indent=2), encoding="utf-8")

        dossier_lines = [
            f"# {V14B_VERSION_TAG} — DAILY TREASURY & GLOBAL INCOMES/OUTCOMES DOSSIER",
            "",
            "## Strict Accounting & SecurityGovernor Guarantees",
            "- **Reconciled Collected Revenue**: `INR 0.00` until verified external bank settlement.",
            "- **Pipeline Value vs Sandbox Separation**: Enforced in SQLite `treasury_ledger`.",
            "- **SecurityGovernor HITL Status**: `GATED_PENDING_APPROVAL` for outbound blasts & transfers.",
            "- **Speculative Guarantees**: Strictly `0` (`zero_speculative_guarantees = True`).",
            "",
            "## 18 Past / Present / Future Income Archetypes",
            "| ID | Era | Title | Settlement Rail | Gross Margin | Cycle |",
            "|---|---|---|---|---|---|",
        ]
        for inc in catalog["incomes_evolution_18"]:
            dossier_lines.append(
                f"| {inc['archetype_id']} | {inc['era']} | {inc['title']} | {inc['settlement_rail']} | {inc['typical_gross_margin_band_pct']} | {inc['working_capital_cycle_days']}d |"
            )
        dossier_lines.extend(
            [
                "",
                "## 18 Past / Present / Future Outcomes & Cost Leakages",
                "| ID | Era | Direction | Title | Benchmark |",
                "|---|---|---|---|---|",
            ]
        )
        for out_item in catalog["outcomes_matrix_18"]:
            dossier_lines.append(
                f"| {out_item['outcome_id']} | {out_item['era']} | {out_item['financial_impact_direction']} | {out_item['title']} | {out_item['target_benchmark']} |"
            )
        dossier_path = out / "DAILY_TREASURY_DOSSIER.md"
        dossier_path.write_text("\n".join(dossier_lines), encoding="utf-8")

        html_path = out / "index.html"
        html_path.write_text(render_daily_treasury_html(), encoding="utf-8")

        artifact_hashes: dict[str, str] = {
            "DAILY_TREASURY_BLUEPRINT.json": _sha256_file(blueprint_path),
            "DAILY_TREASURY_DOSSIER.md": _sha256_file(dossier_path),
            "daily_treasury.db": _sha256_file(db_path),
            "index.html": _sha256_file(html_path),
        }
        for sp in sorted(generated_scripts):
            p = Path(sp)
            artifact_hashes[f"incomes/{p.name}"] = _sha256_file(p)

        manifest_body = {
            "version": V14B_VERSION_TAG,
            "status": "DAILY_TREASURY_V14B_COMPLETE",
            "output_dir": str(out),
            "incomes_evolution_count": len(INCOMES_EVOLUTION_18),
            "outcomes_matrix_count": len(OUTCOMES_MATRIX_18),
            "global_money_mechanisms_count": len(GLOBAL_MONEY_UNIVERSE),
            "profit_ladder_levels_count": len(PROFIT_LADDER_LEVELS),
            "income_scripts_count": len(generated_scripts),
            "real_settled_revenue_inr": cycle_res["accounting"]["real_settled_revenue_inr"],
            "sandbox_net_inr": cycle_res["sandbox_verification"]["sandbox_net_inr"],
            "zero_speculative_guarantees": catalog["totals"]["zero_speculative_guarantees"],
            "artifact_hashes": artifact_hashes,
        }
        manifest_sha = _sha256_bytes(json.dumps(manifest_body, sort_keys=True).encode())
        manifest_body["manifest_sha256"] = manifest_sha

        manifest_path = out / "DAILY_TREASURY_MANIFEST.json"
        manifest_path.write_text(json.dumps(manifest_body, indent=2), encoding="utf-8")
        return manifest_body


__all__ = [
    "V14B_VERSION_TAG",
    "DailyTreasuryOutcomesEngine",
    "render_daily_treasury_html",
]
