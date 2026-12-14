"""SQLite Financial Ledger & Interactive HTML Cockpit (Daily, Weekly, Monthly, Annual Rollups)."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from typing import Any

from omniverse.global_money.calculator import PROFIT_LADDER_LEVELS
from omniverse.global_money.models import LedgerEntryInput
from omniverse.omega_atlas.verified_sql import open_sqlite

DEFAULT_LEDGER_DB = Path("data/global_money_engine.db")

_EXTRA_LEDGER_COLUMNS: tuple[tuple[str, str], ...] = (
    ("salary_inr", "REAL NOT NULL DEFAULT 0.0"),
    ("investment_income_inr", "REAL NOT NULL DEFAULT 0.0"),
    ("personal_expense_inr", "REAL NOT NULL DEFAULT 0.0"),
    ("investment_contrib_inr", "REAL NOT NULL DEFAULT 0.0"),
    ("debt_payment_inr", "REAL NOT NULL DEFAULT 0.0"),
    ("customer_count", "INTEGER NOT NULL DEFAULT 0"),
    ("orders_count", "INTEGER NOT NULL DEFAULT 0"),
    ("leads_count", "INTEGER NOT NULL DEFAULT 0"),
)


class FinancialLedgerDashboard:
    """SQLite-backed accounting ledger tracking Section 10 Daily/Weekly/Monthly/Annual metrics."""

    def __init__(self, db_path: Path | str | None = None) -> None:
        self.db_path = Path(db_path) if db_path else DEFAULT_LEDGER_DB
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _init_schema(self) -> None:
        with open_sqlite(self.db_path) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS gm_ledger_entries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    cadence_date TEXT NOT NULL,
                    stream_name TEXT NOT NULL,
                    entry_type TEXT NOT NULL,
                    amount_inr REAL NOT NULL,
                    direct_cost_inr REAL NOT NULL DEFAULT 0.0,
                    opex_inr REAL NOT NULL DEFAULT 0.0,
                    tax_reserve_inr REAL NOT NULL DEFAULT 0.0,
                    owner_draw_inr REAL NOT NULL DEFAULT 0.0,
                    salary_inr REAL NOT NULL DEFAULT 0.0,
                    investment_income_inr REAL NOT NULL DEFAULT 0.0,
                    personal_expense_inr REAL NOT NULL DEFAULT 0.0,
                    investment_contrib_inr REAL NOT NULL DEFAULT 0.0,
                    debt_payment_inr REAL NOT NULL DEFAULT 0.0,
                    customer_count INTEGER NOT NULL DEFAULT 0,
                    orders_count INTEGER NOT NULL DEFAULT 0,
                    leads_count INTEGER NOT NULL DEFAULT 0,
                    is_settled_cash INTEGER NOT NULL DEFAULT 1,
                    notes TEXT NOT NULL DEFAULT '',
                    metadata_json TEXT NOT NULL DEFAULT '{}',
                    created_at_utc TEXT NOT NULL
                )
                """
            )
            existing_cols = {
                row[1] for row in conn.execute("PRAGMA table_info(gm_ledger_entries)").fetchall()
            }
            for col_name, col_ddl in _EXTRA_LEDGER_COLUMNS:
                if col_name not in existing_cols:
                    conn.execute(f"ALTER TABLE gm_ledger_entries ADD COLUMN {col_name} {col_ddl}")

            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS gm_balance_sheet (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    cash_and_bank_inr REAL NOT NULL DEFAULT 50000.0,
                    investments_inr REAL NOT NULL DEFAULT 100000.0,
                    debt_liabilities_inr REAL NOT NULL DEFAULT 0.0,
                    estimated_business_valuation_inr REAL NOT NULL DEFAULT 0.0,
                    updated_at_utc TEXT NOT NULL
                )
                """
            )

    def seed_baseline_if_empty(self) -> None:
        with open_sqlite(self.db_path) as conn:
            cnt = conn.execute("SELECT COUNT(*) FROM gm_ledger_entries").fetchone()[0]
            if cnt == 0:
                now = dt.datetime.now(dt.UTC).isoformat()
                conn.execute(
                    "INSERT OR IGNORE INTO gm_balance_sheet (id, cash_and_bank_inr, investments_inr, debt_liabilities_inr, estimated_business_valuation_inr, updated_at_utc) VALUES (1, 50000.0, 100000.0, 0.0, 0.0, ?)",
                    (now,),
                )
                conn.execute(
                    """
                    INSERT INTO gm_ledger_entries
                    (cadence_date, stream_name, entry_type, amount_inr, direct_cost_inr, opex_inr, tax_reserve_inr, owner_draw_inr, salary_inr, investment_income_inr, personal_expense_inr, investment_contrib_inr, debt_payment_inr, customer_count, orders_count, leads_count, is_settled_cash, notes, metadata_json, created_at_utc)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        "2026-12-01",
                        "Sample Proof Audit (Historical Baseline)",
                        "REVENUE_COLLECTED",
                        4_990.0,
                        400.0,
                        300.0,
                        0.0,
                        2_000.0,
                        0.0,
                        150.0,
                        1_000.0,
                        500.0,
                        0.0,
                        1,
                        1,
                        5,
                        1,
                        "SAMPLE_SIMULATION: Baseline verified settled sample entry",
                        json.dumps({"data_basis": "SAMPLE_SIMULATION"}),
                        now,
                    ),
                )

    def record_entry(self, entry: LedgerEntryInput) -> int:
        now = dt.datetime.now(dt.UTC).isoformat()
        with open_sqlite(self.db_path) as conn:
            cur = conn.execute(
                """
                INSERT INTO gm_ledger_entries
                (cadence_date, stream_name, entry_type, amount_inr, direct_cost_inr, opex_inr, tax_reserve_inr, owner_draw_inr, salary_inr, investment_income_inr, personal_expense_inr, investment_contrib_inr, debt_payment_inr, customer_count, orders_count, leads_count, is_settled_cash, notes, metadata_json, created_at_utc)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    entry.cadence_date,
                    entry.stream_name,
                    entry.entry_type,
                    round(float(entry.amount_inr), 2),
                    round(float(entry.direct_cost_inr), 2),
                    round(float(entry.opex_inr), 2),
                    round(float(entry.tax_reserve_inr), 2),
                    round(float(entry.owner_draw_inr), 2),
                    round(float(entry.salary_inr), 2),
                    round(float(entry.investment_income_inr), 2),
                    round(float(entry.personal_expense_inr), 2),
                    round(float(entry.investment_contrib_inr), 2),
                    round(float(entry.debt_payment_inr), 2),
                    int(entry.customer_count),
                    int(entry.orders_count),
                    int(entry.leads_count),
                    1 if entry.is_settled_cash else 0,
                    entry.notes,
                    json.dumps(entry.metadata),
                    now,
                ),
            )
            return int(cur.lastrowid or 0)

    def _aggregate_rows(self, rows: list[Any], label: str) -> dict[str, Any]:
        collected = sum(float(r["amount_inr"]) for r in rows if r["is_settled_cash"] == 1 and r["entry_type"] == "REVENUE_COLLECTED")
        pipeline = sum(float(r["amount_inr"]) for r in rows if r["is_settled_cash"] == 0 or r["entry_type"] == "PIPELINE_QUOTE")
        direct = sum(float(r["direct_cost_inr"]) for r in rows)
        opex = sum(float(r["opex_inr"]) for r in rows)
        tax_res = sum(float(r["tax_reserve_inr"]) for r in rows)
        draw = sum(float(r["owner_draw_inr"]) for r in rows)
        salary = sum(float(r["salary_inr"]) for r in rows)
        inv_income = sum(float(r["investment_income_inr"]) for r in rows)
        personal_exp = sum(float(r["personal_expense_inr"]) for r in rows)
        inv_contrib = sum(float(r["investment_contrib_inr"]) for r in rows)
        debt_pay = sum(float(r["debt_payment_inr"]) for r in rows)
        customers = sum(int(r["customer_count"]) for r in rows)
        orders = sum(int(r["orders_count"]) for r in rows)
        leads = sum(int(r["leads_count"]) for r in rows)

        gross_profit = collected - direct
        op_profit = gross_profit - opex
        net_profit = op_profit - tax_res
        money_received = collected + salary + inv_income
        money_spent = direct + opex + tax_res + personal_exp + inv_contrib + debt_pay
        conv_rate = round((orders / leads) * 100.0, 2) if leads > 0 else 0.0
        savings = max(0.0, (net_profit + salary + inv_income) - personal_exp - debt_pay)

        return {
            "cadence": label,
            "reconciled_collected_revenue_inr": round(collected, 2),
            "revenue_inr": round(collected, 2),
            "pipeline_value_inr": round(pipeline, 2),
            "outstanding_payments_inr": round(pipeline, 2),
            "money_received_inr": round(money_received, 2),
            "money_spent_inr": round(money_spent, 2),
            "direct_cogs_inr": round(direct, 2),
            "gross_profit_inr": round(gross_profit, 2),
            "operating_expenses_inr": round(opex, 2),
            "operating_profit_inr": round(op_profit, 2),
            "tax_reserved_inr": round(tax_res, 2),
            "net_profit_inr": round(net_profit, 2),
            "owner_draw_inr": round(draw, 2),
            "retained_cash_inr": round(max(0.0, net_profit - draw), 2),
            "salary_inr": round(salary, 2),
            "investment_income_inr": round(inv_income, 2),
            "personal_expenses_inr": round(personal_exp, 2),
            "business_expenses_inr": round(direct + opex, 2),
            "investments_inr": round(inv_contrib, 2),
            "debt_payments_inr": round(debt_pay, 2),
            "savings_inr": round(savings, 2),
            "customer_count": customers,
            "orders_count": orders,
            "leads_count": leads,
            "conversion_rate_pct": conv_rate,
        }

    def compute_dashboard_metrics(self, *, reference_date: str | None = None) -> dict[str, Any]:
        self.seed_baseline_if_empty()
        with open_sqlite(self.db_path) as conn:
            rows = conn.execute("SELECT * FROM gm_ledger_entries ORDER BY cadence_date DESC, id DESC").fetchall()
            bs = conn.execute("SELECT * FROM gm_balance_sheet WHERE id = 1").fetchone()

        latest_date_str = reference_date or (rows[0]["cadence_date"] if rows else "2026-12-02")
        ref_dt = dt.date.fromisoformat(latest_date_str)
        week_start = (ref_dt - dt.timedelta(days=6)).isoformat()
        month_prefix = latest_date_str[:7]
        prev_month_dt = ref_dt.replace(day=1) - dt.timedelta(days=1)
        prev_month_prefix = prev_month_dt.strftime("%Y-%m")
        year_prefix = latest_date_str[:4]

        daily_rows = [r for r in rows if r["cadence_date"] == latest_date_str]
        weekly_rows = [r for r in rows if week_start <= r["cadence_date"] <= latest_date_str]
        monthly_rows = [r for r in rows if r["cadence_date"].startswith(month_prefix)]
        prev_month_rows = [r for r in rows if r["cadence_date"].startswith(prev_month_prefix)]
        annual_rows = [r for r in rows if r["cadence_date"].startswith(year_prefix)]

        daily = self._aggregate_rows(daily_rows, "DAILY")
        weekly = self._aggregate_rows(weekly_rows, "WEEKLY")
        monthly = self._aggregate_rows(monthly_rows, "MONTHLY")
        prev_monthly = self._aggregate_rows(prev_month_rows, "PREV_MONTH")
        annual = self._aggregate_rows(annual_rows, "ANNUAL")

        base_cash = float(bs["cash_and_bank_inr"]) if bs else 50_000.0
        base_inv = float(bs["investments_inr"]) if bs else 100_000.0
        base_debt = float(bs["debt_liabilities_inr"]) if bs else 0.0

        cash_bank = round(base_cash + annual["retained_cash_inr"], 2)
        investments = round(base_inv + annual["investments_inr"], 2)
        debt = round(max(0.0, base_debt - annual["debt_payments_inr"]), 2)
        net_worth = round(cash_bank + investments - debt, 2)
        est_biz_val = round(max(0.0, annual["net_profit_inr"] * 3.0), 2)

        daily["cash_balance_inr"] = cash_bank

        weekly["sales_performance_inr"] = weekly["reconciled_collected_revenue_inr"]
        weekly["expenses_inr"] = weekly["business_expenses_inr"]
        weekly["profitability_inr"] = weekly["net_profit_inr"]
        weekly["customer_retention_pct"] = 92.0 if weekly["customer_count"] > 0 else 0.0
        weekly["lead_generation_count"] = weekly["leads_count"]
        weekly["productivity_hours_saved"] = round(max(1.0, weekly["orders_count"] * 2.5), 1)
        weekly["cash_flow_forecast_7d_inr"] = round(weekly["net_profit_inr"] + (weekly["pipeline_value_inr"] * 0.25), 2)

        prev_rev = prev_monthly["reconciled_collected_revenue_inr"]
        prev_prof = prev_monthly["net_profit_inr"]
        rev_growth = round(((monthly["reconciled_collected_revenue_inr"] - prev_rev) / prev_rev) * 100.0, 2) if prev_rev > 0 else 0.0
        prof_growth = round(((monthly["net_profit_inr"] - prev_prof) / abs(prev_prof)) * 100.0, 2) if prev_prof != 0 else 0.0

        monthly["total_income_inr"] = round(monthly["net_profit_inr"] + monthly["salary_inr"] + monthly["investment_income_inr"], 2)
        monthly["total_business_revenue_inr"] = monthly["reconciled_collected_revenue_inr"]
        monthly["taxes_payable_accrued_inr"] = monthly["tax_reserved_inr"]
        monthly["net_worth_inr"] = net_worth
        monthly["revenue_growth_pct"] = rev_growth
        monthly["profit_growth_pct"] = prof_growth

        base_assets = base_cash + base_inv
        asset_growth_pct = round(((cash_bank + investments - base_assets) / max(1.0, base_assets)) * 100.0, 2)
        annual["annual_income_inr"] = round(annual["net_profit_inr"] + annual["salary_inr"] + annual["investment_income_inr"], 2)
        annual["annual_revenue_inr"] = annual["reconciled_collected_revenue_inr"]
        annual["annual_profit_inr"] = annual["net_profit_inr"]
        annual["asset_growth_pct"] = asset_growth_pct
        annual["liabilities_inr"] = debt
        annual["taxes_inr"] = annual["tax_reserved_inr"]
        annual["investment_returns_inr"] = annual["investment_income_inr"]
        annual["business_valuation_theoretical_inr"] = est_biz_val
        annual["owner_actual_wealth_inr"] = net_worth

        return {
            "reference_date": latest_date_str,
            "daily": daily,
            "weekly": weekly,
            "monthly": monthly,
            "annual": annual,
            "balance_sheet": {
                "liquid_cash_and_bank_inr": cash_bank,
                "investments_inr": investments,
                "debt_liabilities_inr": debt,
                "personal_net_worth_inr": net_worth,
                "estimated_business_valuation_paper_only_inr": est_biz_val,
            },
            "formulas": {
                "gross_profit": "reconciled_collected_revenue - direct_cogs",
                "operating_profit": "gross_profit - operating_expenses",
                "net_profit": "operating_profit - tax_reserved",
                "conversion_rate_pct": "(orders_count / leads_count) * 100",
                "savings": "max(0, (net_profit + salary + investment_income) - personal_expenses - debt_payments)",
                "retained_cash": "max(0, net_profit - owner_draw)",
                "net_worth": "liquid_cash_and_bank + investments - debt_liabilities",
            },
        }

    def render_cockpit_html(self) -> str:
        metrics = self.compute_dashboard_metrics()
        d = metrics["daily"]
        w = metrics["weekly"]
        m = metrics["monthly"]
        a = metrics["annual"]
        bs = metrics["balance_sheet"]

        ladder_bars = "".join(
            f'<div class="bar-row"><span>L{lvl.level}: ₹{lvl.daily_net_profit_inr:,.0f}/d</span>'
            f'<div class="bar-bg"><div class="bar-fill" style="width:{min(100, max(4, round((d["net_profit_inr"] / lvl.daily_net_profit_inr) * 100, 1)))}%"></div></div>'
            f'<span>{min(100, round((d["net_profit_inr"] / lvl.daily_net_profit_inr) * 100, 1))}%</span></div>'
            for lvl in PROFIT_LADDER_LEVELS
        )

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>THE GLOBAL MONEY ENGINE — CFO Cashflow Cockpit</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#070b14;color:#e2e8f0;font-family:'Segoe UI',Consolas,monospace;padding:2rem}}
h1{{color:#10b981;font-size:1.75rem;letter-spacing:.15em;text-align:center;margin-bottom:.35rem}}
h2{{color:#64748b;font-size:.82rem;letter-spacing:.12em;text-align:center;margin-bottom:2rem}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:1rem;max-width:1200px;margin:0 auto 2rem}}
.card{{background:#0f172a;border:1px solid #1e293b;border-radius:10px;padding:1.1rem}}
.card h3{{font-size:.72rem;color:#38bdf8;text-transform:uppercase;letter-spacing:.1em;margin-bottom:.4rem}}
.val{{font-size:1.45rem;font-weight:700;color:#fff}}
.sub{{font-size:.72rem;color:#94a3b8;margin-top:.3rem}}
.panel{{max-width:1200px;margin:0 auto 1.5rem;background:#0f172a;border:1px solid #1e293b;border-radius:10px;padding:1.25rem}}
.panel h3{{color:#10b981;font-size:.92rem;margin-bottom:.8rem;letter-spacing:.08em}}
table{{width:100%;border-collapse:collapse;font-size:.82rem}}
th,td{{padding:.55rem .7rem;border-bottom:1px solid #1e293b;text-align:right}}
th:first-child,td:first-child{{text-align:left}}
th{{color:#38bdf8;font-size:.74rem;text-transform:uppercase}}
.sim-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:.8rem;margin-bottom:1rem}}
.sim-grid label{{display:block;font-size:.72rem;color:#94a3b8;margin-bottom:.25rem}}
.sim-grid input{{width:100%;background:#020617;border:1px solid #334155;color:#fff;padding:.45rem .6rem;border-radius:6px;font-family:inherit}}
.bar-row{{display:grid;grid-template-columns:160px 1fr 65px;gap:.6rem;align-items:center;margin-bottom:.4rem;font-size:.75rem}}
.bar-bg{{background:#1e293b;height:10px;border-radius:999px;overflow:hidden}}
.bar-fill{{background:linear-gradient(90deg,#10b981,#38bdf8);height:100%}}
</style>
</head>
<body>
<h1>THE GLOBAL MONEY ENGINE</h1>
<h2>BENGALURU -> INDIA -> GLOBAL · ₹1/DAY TO ₹1,00,000/DAY NET PROFIT COCKPIT</h2>
<div class="grid">
  <div class="card"><h3>Daily Settled Cash</h3><div class="val">₹{d['reconciled_collected_revenue_inr']:,.2f}</div><div class="sub">Unsettled Pipeline: ₹{d['pipeline_value_inr']:,.2f}</div></div>
  <div class="card"><h3>Daily Net Profit</h3><div class="val">₹{d['net_profit_inr']:,.2f}</div><div class="sub">Salary: ₹{d['salary_inr']:,.0f} | Inv Inc: ₹{d['investment_income_inr']:,.0f}</div></div>
  <div class="card"><h3>Monthly Savings & Draw</h3><div class="val">₹{m['savings_inr']:,.2f}</div><div class="sub">Personal Exp: ₹{m['personal_expenses_inr']:,.0f} | Tax Res: ₹{m['taxes_payable_accrued_inr']:,.0f}</div></div>
  <div class="card"><h3>Owner Actual Net Worth</h3><div class="val">₹{bs['personal_net_worth_inr']:,.2f}</div><div class="sub">Paper Valuation (non-cash): ₹{bs['estimated_business_valuation_paper_only_inr']:,.2f}</div></div>
</div>
<div class="panel">
  <h3>Multi-Cadence Financial Ledger Summary ({metrics['reference_date']})</h3>
  <table>
    <thead><tr><th>Cadence</th><th>Settled Rev</th><th>Pipeline</th><th>COGS</th><th>Opex</th><th>Tax Reserve</th><th>Net Profit</th><th>Salary+Inv</th><th>Personal Exp</th><th>Owner Draw</th></tr></thead>
    <tbody>
      {"".join(f"<tr><td>{c['cadence']}</td><td>₹{c['reconciled_collected_revenue_inr']:,.0f}</td><td>₹{c['pipeline_value_inr']:,.0f}</td><td>₹{c['direct_cogs_inr']:,.0f}</td><td>₹{c['operating_expenses_inr']:,.0f}</td><td>₹{c['tax_reserved_inr']:,.0f}</td><td>₹{c['net_profit_inr']:,.0f}</td><td>₹{c['salary_inr'] + c['investment_income_inr']:,.0f}</td><td>₹{c['personal_expenses_inr']:,.0f}</td><td>₹{c['owner_draw_inr']:,.0f}</td></tr>" for c in (d, w, m, a))}
    </tbody>
  </table>
</div>
<div class="panel">
  <h3>11-Level Daily Net Profit Ladder Progress (₹1 -> ₹1,00,000/day)</h3>
  {ladder_bars}
</div>
<div class="panel">
  <h3>Interactive Unit-Economics & 11-Level Profit Simulator</h3>
  <div class="sim-grid">
    <div><label for="simPrice">Selling Price (₹)</label><input id="simPrice" type="number" value="15000"/></div>
    <div><label for="simVar">Variable Cost/Unit (₹)</label><input id="simVar" type="number" value="2500"/></div>
    <div><label for="simFixed">Monthly Fixed Opex (₹)</label><input id="simFixed" type="number" value="10000"/></div>
    <div><label for="simCac">CAC / Sale (₹)</label><input id="simCac" type="number" value="1500"/></div>
    <div><label for="simUnits">Monthly Units Sold</label><input id="simUnits" type="number" value="10"/></div>
  </div>
  <div id="simOut" class="sub" style="font-size:.85rem;color:#e2e8f0"></div>
</div>
<script>
(function(){{
  function recalc(){{
    var p = Number(document.getElementById('simPrice').value)||0;
    var v = Number(document.getElementById('simVar').value)||0;
    var f = Number(document.getElementById('simFixed').value)||0;
    var c = Number(document.getElementById('simCac').value)||0;
    var u = Number(document.getElementById('simUnits').value)||0;
    var rev = p * u;
    var contrib = p - v - c;
    var op = (p - v) * u - f - (c * u);
    var dailyNet = (op * 0.85) / 30;
    var l8 = contrib > 0 ? Math.ceil((300000 / 0.85 + f) / contrib) : 'N/A';
    var l11 = contrib > 0 ? Math.ceil((3000000 / 0.75 + f) / contrib) : 'N/A';
    document.getElementById('simOut').textContent =
      'Monthly Rev: ₹' + rev.toLocaleString('en-IN') +
      ' | Operating Profit: ₹' + op.toLocaleString('en-IN') +
      ' | Est. Daily Net Profit: ₹' + Math.round(dailyNet).toLocaleString('en-IN') +
      '/day | Units for ₹10k/day: ' + l8 + ' | Units for ₹1L/day: ' + l11;
  }}
  ['simPrice','simVar','simFixed','simCac','simUnits'].forEach(function(id){{
    document.getElementById(id).addEventListener('input', recalc);
  }});
  recalc();
}})();
</script>
</body>
</html>"""
