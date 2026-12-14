"""Materializer building Deliverables 1-10, 24 n8n JSONs, Antigravity Sidecars, Cockpit HTML & Prompt Pack."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
from typing import Any

from omniverse.global_money.automation import BusinessAutomationArchitect
from omniverse.global_money.benchmarks import GlobalBenchmarkDatabase
from omniverse.global_money.calculator import (
    PROFIT_LADDER_LEVELS,
    DailyProfitCalculator,
)
from omniverse.global_money.dashboard import DEFAULT_LEDGER_DB, FinancialLedgerDashboard
from omniverse.global_money.models import UnitEconomicsInput
from omniverse.global_money.opportunities import (
    OPPORTUNITY_FILTER_LENSES,
    OpportunityDatabase,
)
from omniverse.global_money.prompt_compiler import export_global_money_prompt_pack
from omniverse.global_money.roadmap_and_ops import (
    EXECUTION_STAGES_7,
    build_daily_operating_system,
    build_first_revenue_action_plan,
    build_personal_roadmap,
    build_portfolio_strategy,
)
from omniverse.global_money.tax_fx import (
    calculate_corporate_tax_115baa,
    calculate_india_new_regime_tax,
    calculate_section_44ada_tax,
    check_gst_requirement,
    compare_currency_purchasing_power,
)
from omniverse.global_money.universe_and_geo import GlobalMoneyMapEngine


class GlobalMoneyDeliverablesBuilder:
    """Materialize all 10 Deliverables of THE GLOBAL MONEY ENGINE deterministically."""

    def build_everything(
        self,
        *,
        docs_dir: Path | str = Path("docs/global_money_engine"),
        dist_dir: Path | str = Path("dist/global_money_engine"),
        db_path: Path | str | None = None,
        export_prompts: bool = False,
    ) -> dict[str, Any]:
        docs_out = Path(docs_dir)
        dist_out = Path(dist_dir)
        docs_out.mkdir(parents=True, exist_ok=True)
        dist_out.mkdir(parents=True, exist_ok=True)

        gmap = GlobalMoneyMapEngine()
        bm_db = GlobalBenchmarkDatabase()
        calc = DailyProfitCalculator()
        opps = OpportunityDatabase()
        arch = BusinessAutomationArchitect()
        dash = FinancialLedgerDashboard(db_path=db_path or DEFAULT_LEDGER_DB)
        dash.seed_baseline_if_empty()

        # 1. Deliverable 1: Global Money Map
        mechs = gmap.list_mechanisms()
        geos = gmap.list_geographies()
        d1 = [
            "# Deliverable 1: Global Money Map (6 Income Universes & 3 Geographical Markets)",
            "",
            f"- **Total Mechanisms:** `{len(mechs)}` across `6` Universes (`A`–`F`).",
            "",
            "| ID | Universe | Mechanism | Who Pays | Margin Band | Auto % | Capital Needed |",
            "|---|---|---|---|---|---:|---|",
            *(f"| `{m.mechanism_id}` | `{m.universe.value}` | {m.name} | {m.who_pays} | {m.gross_margin_band_pct} | {m.automation_potential_pct}% | {m.startup_capital_band_inr} |" for m in mechs),
            "",
            "## Geographical Markets (Bengaluru -> India -> Global)",
            *(f"- **{g.title}** — Ceiling: `{g.solo_daily_profit_ceiling_inr}` | Tickets: `{g.typical_b2b_ticket_range}` | Hubs: {', '.join(g.neighborhood_or_hub_clusters)}" for g in geos),
        ]
        (docs_out / "01_global_money_map.md").write_text("\n".join(d1) + "\n", encoding="utf-8")

        # 2. Deliverable 2: Global Income Benchmark Database
        bms = bm_db.list_benchmarks()
        d2 = [
            "# Deliverable 2: Global Income & Compensation Benchmark Database",
            "",
            f"- **Total Verified Aggregate Records:** `{len(bms)}` across `{len({b.country for b in bms})}` countries & `{len({b.persona_category for b in bms})}` persona categories.",
            "",
            "| ID | Persona | Role | City / Country | Annual Gross (INR) | Monthly Take-Home | Daily Net | Source |",
            "|---|---|---|---|---:|---:|---:|---|",
            *(f"| `{b.benchmark_id}` | {b.persona_category} | {b.role_title} | {b.city}, {b.country} | ₹{b.annual_ctc_or_gross_inr:,.0f} | ₹{b.estimated_monthly_take_home_inr:,.0f} | ₹{b.daily_equivalent_inr:,.0f} | {b.source} |" for b in bms),
        ]
        (docs_out / "02_global_income_benchmarks.md").write_text("\n".join(d2) + "\n", encoding="utf-8")

        # 3. Deliverable 3: ₹1 to ₹1 Lakh Daily Profit Calculator (CFO Definitions, Scenarios & Dual Ladder)
        base_offer = UnitEconomicsInput(
            model_name="Bengaluru B2B AI Workflow Retainer (₹15,000/mo)",
            initial_investment_inr=10_000.0,
            startup_costs_inr=5_000.0,
            monthly_fixed_expenses_inr=10_000.0,
            variable_cost_per_unit_inr=2_500.0,
            selling_price_inr=15_000.0,
            monthly_units_sold=10,
            cac_inr=1_500.0,
            avg_customer_lifespan_months=6.0,
            is_recurring=True,
            tax_mode="SEC_44ADA",
        )
        scenarios = calc.run_scenarios(base_offer)
        blr_plans = calc.solve_all_11_levels(
            offer_name="Bengaluru AI Ops Retainer (₹15k/mo)",
            selling_price_inr=15_000.0,
            variable_cost_per_unit_inr=2_500.0,
            monthly_fixed_expenses_inr=10_000.0,
            cac_inr=1_500.0,
            tax_mode="SEC_44ADA",
        )
        saas_plans = calc.solve_all_11_levels(
            offer_name="Global USD B2B SaaS ($49/mo)",
            selling_price_inr=4_532.50,
            variable_cost_per_unit_inr=680.0,
            monthly_fixed_expenses_inr=15_000.0,
            cac_inr=900.0,
            tax_mode="CORP_115BAA",
        )
        fx_comp = compare_currency_purchasing_power(amount_inr=100_000.0)
        gst_info = check_gst_requirement(annual_turnover_inr=2_500_000.0, supply_type="SERVICES", is_export=True)
        d3 = [
            "# Deliverable 3: ₹1 to ₹1,00,000 Daily Net Profit Calculator & CFO Unit Economics",
            "",
            "## 1. Strict Financial Definitions (Never Confuse Top-Line With Personal Cash)",
            "- **Revenue:** Total sales earned.",
            "- **Gross Profit:** Revenue minus direct COGS/variable delivery costs.",
            "- **Operating Profit:** Gross profit minus fixed operating expenses and CAC spend.",
            "- **Net Profit:** Operating profit minus estimated direct taxes.",
            "- **Cash Flow:** Actual money entering and leaving the bank account (accounting for receivables/payables timing).",
            "- **Salary vs. Owner's Draw:** Employee payroll vs. cash withdrawn by owner from post-tax profit.",
            "- **Valuation & ARR:** Estimated theoretical multiple and annualized recurring sales — NOT personal liquid cash.",
            "",
            "## 2. Low / Base / High Scenario Sensitivity (`Bengaluru B2B AI Workflow Retainer` @ 10 units base)",
            "| Scenario | Units/Mo | Monthly Rev | Gross Profit | Operating Profit | Monthly Tax | Net Profit/Mo | Daily Net Profit | Owner Draw/Yr | LTV:CAC |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
            *(
                f"| `{sc.value}` | {res.monthly_units_sold} | ₹{res.monthly_revenue_inr:,.0f} | ₹{res.gross_profit_monthly_inr:,.0f} | ₹{res.operating_profit_monthly_inr:,.0f} | ₹{res.taxes_monthly_inr:,.0f} | ₹{res.net_profit_monthly_inr:,.0f} | ₹{res.daily_net_profit_inr:,.0f} | ₹{res.owner_take_home_annual_inr:,.0f} | {res.ltv_cac_ratio}x |"
                for sc, res in scenarios.items()
            ),
            "",
            "## 3. All 11 Daily Net-Profit Levels (`₹1` -> `₹1,00,000/day`)",
            "| Level | Label | Daily Net Target | 30-Day Equiv | 365-Day Equiv | BLR Retainers (₹15k/mo) | Global SaaS ($49/mo) | Global SaaS Rev/Mo |",
            "|---:|---|---:|---:|---:|---:|---:|---:|",
            *(
                f"| {lvl.level} | {lvl.label} | ₹{lvl.daily_net_profit_inr:,.0f} | ₹{lvl.monthly_30d_equivalent_inr:,.0f} | ₹{lvl.annual_365d_equivalent_inr:,.0f} | {bpl.required_monthly_units:,} | {spl.required_monthly_units:,} | ₹{spl.required_monthly_revenue_inr:,.0f} |"
                for lvl, bpl, spl in zip(PROFIT_LADDER_LEVELS, blr_plans, saas_plans)
            ),
            "",
            "## 4. India FY 2026-27 Tax, GST & Currency Leverage",
            f"- **Salaried 0-Tax Cap:** ₹12,75,000 gross -> Tax ₹{calculate_india_new_regime_tax(1_275_000.0, is_salaried=True)['total_tax_inr']:,.0f}",
            f"- **Sec 44ADA ₹75L Digital Receipts:** Tax ₹{calculate_section_44ada_tax(gross_receipts_inr=7_500_000.0)['total_tax_inr']:,.0f}",
            f"- **Sec 115BAA Pvt Ltd (₹1.34L/day PBT):** Post-Tax ₹{calculate_corporate_tax_115baa(profit_before_tax_inr=133_633.0)['profit_after_tax_inr']:,.0f}/day",
            f"- **GST / Export LUT:** {gst_info['note']}",
            "- **₹1,00,000 FX Equivalents:** " + ", ".join(f"{k} {v['foreign_amount']:,.2f}" for k, v in fx_comp["equivalents"].items()),
        ]
        (docs_out / "03_daily_profit_calculator.md").write_text("\n".join(d3) + "\n", encoding="utf-8")

        # 4. Deliverable 4: Ranked Opportunity Database
        ranked = opps.rank_opportunities()
        rejected = opps.list_rejected_ideas()
        d4 = [
            "# Deliverable 4: Ranked Opportunity Database & Weak-Idea Audit",
            "",
            "| ID | Score | Opportunity | Net Margin | Days to Cash | Startup Capital | BBA IB Fit |",
            "|---|---:|---|---:|---:|---:|---|",
            *(f"| `{o.opportunity_id}` | {o.opportunity_score} | {o.title} | {o.net_margin_pct}% | {o.time_to_first_payment_days}d | ₹{o.startup_capital_inr:,.0f} | {o.bba_ib_fit_reason} |" for o in ranked),
            "",
            "## Filter Lenses Coverage",
            *(f"- `{lens}`: `{len(opps.filter_by_lens(lens))}` qualifying opportunities" for lens in OPPORTUNITY_FILTER_LENSES),
            "",
            "## Weak / Rejected Ideas",
            *(f"- **{r.idea}**: {r.unit_economics_flaw} ({r.risk_warning})" for r in rejected),
        ]
        (docs_out / "04_ranked_opportunities.md").write_text("\n".join(d4) + "\n", encoding="utf-8")

        # 5. Deliverable 5: Personal Execution Roadmap
        d5 = [
            "# Deliverable 5: 7-Stage & 7d-12m Personal Execution Roadmap (Bengaluru BBA IB)",
            "",
            "## 7 Progressive Stages",
            "| Stage | Range (Daily Net) | Required Sales | AOV | Capital | Hrs/Wk | Primary Bottleneck | Next Milestone |",
            "|---:|---|---|---|---|---|---|---|",
            *(f"| {s.stage} | ₹{s.min_daily_inr:,.0f}–₹{s.max_daily_inr:,.0f} | {s.required_sales_per_month} | {s.typical_aov_inr} | {s.capital_needed_inr} | {s.weekly_work_hours} | {s.bottlenecks} | {s.next_milestone} |" for s in EXECUTION_STAGES_7),
            "",
            "## 7-Day to 12-Month Horizons",
            *(f"- **{h['horizon']} ({h['target_daily_net_inr']}):** {h['title']}\n  - " + "\n  - ".join(h["objectives"]) for h in build_personal_roadmap()),
        ]
        (docs_out / "05_personal_execution_roadmap.md").write_text("\n".join(d5) + "\n", encoding="utf-8")

        # 6. Deliverable 6: Automation Blueprint (24 Workflows + Antigravity Sidecars)
        n8n_paths = arch.export_n8n_workflows(dist_out / "n8n_workflows")
        ag_pack = arch.compile_antigravity_automation_pack()
        (dist_out / "antigravity_automation_pack.json").write_text(json.dumps(ag_pack, indent=2), encoding="utf-8")
        d6 = [
            "# Deliverable 6: 24 Business-Ops Workflows, n8n Designs & Human Controls",
            "",
            "Human-in-the-Loop (`SecurityGovernor`) enforcement: outbound client messages, commercial proposals, invoices, payment reminders, upsell offers, and statutory tax filings pause in `PendingActionsQueue` until human sign-off.",
            "",
            "| ID | Workflow | Category | Trigger | Cron | Integrations | Setup / Maint (INR) | Error Handling | Human Gate |",
            "|---|---|---|---|---|---|---:|---|---|",
            *(f"| `{w.workflow_id}` | {w.name} | {w.category} | `{w.trigger_type}` | `{w.cron_schedule}` | {', '.join(w.integrations)} | ₹{w.setup_cost_inr:,.0f} / ₹{w.monthly_maintenance_inr:,.0f} | {w.error_handling} | `{w.requires_human_approval}` |" for w in arch.list_workflows()),
        ]
        (docs_out / "06_automation_blueprint.md").write_text("\n".join(d6) + "\n", encoding="utf-8")

        # 7. Deliverable 7: Financial Dashboard
        snap = dash.compute_dashboard_metrics()
        cockpit_html = dash.render_cockpit_html()
        (dist_out / "global_money_cockpit.html").write_text(cockpit_html, encoding="utf-8")
        d7 = [
            "# Deliverable 7: Centralized Financial Ledger & Cockpit",
            "",
            f"- **HTML Cockpit:** `{(dist_out / 'global_money_cockpit.html').as_posix()}`",
            "- **SQLite Ledger Tables:** `gm_ledger_entries` (settled vs pipeline flag, COGS, opex, tax reserve, owner draw, salary, investment income, personal expense, savings, customers/orders/leads) and `gm_balance_sheet`.",
            "",
            "## Multi-Cadence Snapshot",
            "| Cadence | Settled Rev | Pipeline | Gross Profit | Opex | Tax Reserve | Net Profit | Salary+Inv | Personal Exp | Owner Draw |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
            *(
                f"| {c['cadence']} | ₹{c['reconciled_collected_revenue_inr']:,.0f} | ₹{c['pipeline_value_inr']:,.0f} | ₹{c['gross_profit_inr']:,.0f} | ₹{c['operating_expenses_inr']:,.0f} | ₹{c['tax_reserved_inr']:,.0f} | ₹{c['net_profit_inr']:,.0f} | ₹{c['salary_inr'] + c['investment_income_inr']:,.0f} | ₹{c['personal_expenses_inr']:,.0f} | ₹{c['owner_draw_inr']:,.0f} |"
                for c in (snap["daily"], snap["weekly"], snap["monthly"], snap["annual"])
            ),
            "",
            f"- **Personal Net Worth:** ₹{snap['balance_sheet']['personal_net_worth_inr']:,.2f} | **Paper Valuation (non-cash):** ₹{snap['balance_sheet']['estimated_business_valuation_paper_only_inr']:,.2f}",
            "",
            "## Accounting Formulas",
            *(f"- `{k}` = `{v}`" for k, v in snap["formulas"].items()),
        ]
        (docs_out / "07_financial_dashboard.md").write_text("\n".join(d7) + "\n", encoding="utf-8")

        # 8. Deliverable 8: Business Portfolio Strategy
        port = build_portfolio_strategy()
        d8 = [
            "# Deliverable 8: Business Portfolio Strategy",
            "",
            f"**Architecture:** {port['strategy_name']}",
            "",
            "## Portfolio Layers",
            *(f"- **{layer['layer']}**: {layer['allocation_focus']} — {layer['purpose']}" for layer in port["layers"]),
            "",
            "## Capital Allocation & Anti-Dilution Rules",
            *(f"- {rule}" for rule in port["allocation_rules"]),
        ]
        (docs_out / "08_portfolio_strategy.md").write_text("\n".join(d8) + "\n", encoding="utf-8")

        # 9. Deliverable 9: Daily Operating System
        dos = build_daily_operating_system()
        d9 = [
            "# Deliverable 9: Daily Operating System (IST)",
            "",
            *(f"- **{b['time_ist']} [{b.get('mode', b['owner'])} / {b['owner']}]:** {b['action']}" for b in dos["blocks"]),
            "",
            f"- **Weekly CFO Audit:** {dos['weekly_cfo_review']}",
        ]
        (docs_out / "09_daily_operating_system.md").write_text("\n".join(d9) + "\n", encoding="utf-8")

        # 10. Deliverable 10: First Revenue Action Plan
        frap = build_first_revenue_action_plan()
        d10 = [
            "# Deliverable 10: First Revenue Action Plan (Bengaluru Lean Launch)",
            "",
            f"**Goal:** {frap['goal']}",
            f"**Primary Offer:** {frap['beachhead_offer']}",
            "",
            "## Target Buyers (Bengaluru & Export Corridor)",
            *(f"- {icp}" for icp in frap["target_icps"]),
            "",
            "## Pricing Architecture",
            *(f"- `{k}`: {v}" for k, v in frap["pricing_tiers"].items()),
            "",
            "## Ethical Customer Discovery & 48-Hour Delivery SOP",
            *(f"- {ch}" for ch in frap["ethical_acquisition_channels"]),
            f"- **Delivery SOP:** {frap['delivery_sop_48h']}",
            f"- **Payment Rails:** {frap['payment_collection_rails']}",
            "",
            "## Execution Checklist",
            *frap["steps"],
            "",
            "## Risk & Reality Controls",
            *(f"- {rk}" for rk in frap["risk_and_reality_checks"]),
        ]
        (docs_out / "10_first_revenue_action_plan.md").write_text("\n".join(d10) + "\n", encoding="utf-8")

        bundle = {
            "status": "GLOBAL_MONEY_BUILD_EVERYTHING_COMPLETE",
            "generated_at_utc": dt.datetime.now(dt.UTC).isoformat(),
            "deliverables_count": 10,
            "mechanisms_count": len(mechs),
            "benchmarks_count": len(bms),
            "opportunities_count": len(ranked),
            "n8n_workflows_count": len(n8n_paths),
            "antigravity_sidecars_count": len(ag_pack["sidecars"]),
            "docs_dir": str(docs_out.resolve()),
            "dist_dir": str(dist_out.resolve()),
            "cockpit_html": str((dist_out / "global_money_cockpit.html").resolve()),
            "ledger_db": str(dash.db_path.resolve()),
        }
        if export_prompts:
            bundle["prompt_pack"] = export_global_money_prompt_pack(include_apex_codex=True)

        bundle["manifest_sha256"] = hashlib.sha256(json.dumps(bundle, sort_keys=True).encode("utf-8")).hexdigest()
        (dist_out / "GLOBAL_MONEY_MANIFEST.json").write_text(json.dumps(bundle, indent=2), encoding="utf-8")
        return bundle
