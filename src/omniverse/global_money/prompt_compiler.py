"""Master Prompt Compiler (V2,000,000,000.0) uniting Global Money Engine + Antigravity + V1B Apex Codex."""

from __future__ import annotations

import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.global_money.automation import BusinessAutomationArchitect
from omniverse.global_money.benchmarks import BENCHMARK_RECORDS
from omniverse.global_money.calculator import (
    PROFIT_LADDER_LEVELS,
    DailyProfitCalculator,
)
from omniverse.global_money.opportunities import OpportunityDatabase
from omniverse.global_money.roadmap_and_ops import (
    EXECUTION_STAGES_7,
    build_daily_operating_system,
    build_first_revenue_action_plan,
    build_personal_roadmap,
    build_portfolio_strategy,
)
from omniverse.global_money.tax_fx import (
    AS_OF_DATE_TAX_FX,
    calculate_corporate_tax_115baa,
    calculate_india_new_regime_tax,
    calculate_section_44ada_tax,
    compare_currency_purchasing_power,
)
from omniverse.global_money.universe_and_geo import (
    GEOGRAPHY_PROFILES,
    GLOBAL_COUNTRY_COMPARISONS,
    GLOBAL_MONEY_UNIVERSE,
)

GLOBAL_MONEY_PROMPT_VERSION = "V2,000,000,000.0-ANTIGRAVITY-GLOBAL-MONEY-OMNIVERSE"
GLOBAL_MONEY_XML_VERSION = "2000000000.0-ANTIGRAVITY-GLOBAL-MONEY-OMNIVERSE"


def _build_markdown(include_apex_codex: bool = True) -> str:
    calc = DailyProfitCalculator()
    ladder_agency = calc.solve_all_11_levels(
        offer_name="AI Workflow Retainer (₹15k/mo)",
        selling_price_inr=15_000.0,
        variable_cost_per_unit_inr=2_500.0,
        monthly_fixed_expenses_inr=10_000.0,
        cac_inr=1_500.0,
        tax_mode="SEC_44ADA",
    )
    ladder_global_saas = calc.solve_all_11_levels(
        offer_name="Global USD B2B SaaS ($49/mo = ₹4,532.50)",
        selling_price_inr=4_532.50,
        variable_cost_per_unit_inr=680.0,
        monthly_fixed_expenses_inr=15_000.0,
        cac_inr=900.0,
        tax_mode="CORP_115BAA",
    )
    opps = OpportunityDatabase()
    ranked = opps.rank_opportunities()
    rejected = opps.list_rejected_ideas()
    arch = BusinessAutomationArchitect()
    wfs = arch.list_workflows()
    ag_pack = arch.compile_antigravity_automation_pack()
    fx_1l = compare_currency_purchasing_power(amount_inr=100_000.0)
    tax_sal_589 = calculate_india_new_regime_tax(58_900_000.0, is_salaried=True)
    tax_44ada_75 = calculate_section_44ada_tax(gross_receipts_inr=7_500_000.0, digital_receipts_pct=100.0)
    corp_134k = calculate_corporate_tax_115baa(profit_before_tax_inr=133_633.0)

    lines: list[str] = [
        f"# {GLOBAL_MONEY_PROMPT_VERSION}: THE BIGGEST & MOST POWERFUL ANTIGRAVITY WEALTH, ECONOMICS & AUTOMATION MASTER PROMPT",
        "",
        f"**As-Of Fiscal & FX Baseline:** `{AS_OF_DATE_TAX_FX}` (`1 USD = ₹92.50`) · **India FY 2026–27 New Tax Regime + Sec 44ADA + Sec 115BAA + GST/LUT**",
        f"**Scope:** `11` Daily Profit Levels (`₹1` to `₹1,00,000/day`) · `6` Income Universes (`{len(GLOBAL_MONEY_UNIVERSE)}` mechanisms) · `3` Geographies (`Bengaluru`, `India`, `11 Global Hubs`) · `{len(BENCHMARK_RECORDS)}` Benchmarks · `{len(ranked)}` Ranked Opportunities · `{len(wfs)}` Automated Workflows + Antigravity `sidecar.json` & `run_workflow` Pack",
        "",
        "---",
        "",
        "## PART 0: THE SUPREME ANTIGRAVITY COPY-PASTE EXECUTION PROMPT",
        "",
        "```markdown",
        f"You are initialized inside Google Antigravity under {GLOBAL_MONEY_PROMPT_VERSION}.",
        "Operate simultaneously as Chief Financial Officer, Principal Software & AI Architect, Global Market Economist, Tax/Compliance Analyst, and Revenue Growth Operator.",
        "",
        "NON-NEGOTIABLE OPERATING CONSTITUTION:",
        "1. REAL SETTLED CASH OVER VANITY: Always distinguish Reconciled Collected Revenue (settled webhook/bank cash) from Pipeline Value, ARR, and Paper Valuation.",
        "2. MARGIN & TAX FIRST: Compute Gross Revenue -> Refunds -> Gateway Fee (UPI 0%/0.4%, Razorpay 2.36%/3.54%, MoR ~5%+$0.50) -> COGS -> CAC -> Fixed Opex -> Operating Profit -> FY26-27 Tax -> Net Profit/Day.",
        "3. ANTIGRAVITY NATIVE EXECUTION: Decompose builds via `invoke_subagent` (`research`, `self`, `browser`), `run_workflow` (`parallel`/`pipeline`), and scoped `sidecar.json` (`CRON_TZ=Asia/Kolkata`). Pass 100% pytest & Ruff before completion.",
        "4. HUMAN-GATED SAFETY (`SecurityGovernor`): Automate research, software builds, pSEO, ledger accounting & morning briefs 100% hands-free. Require explicit human sign-off for outbound bulk messaging, contracts, refunds, GST/tax filings & live capital transfers.",
        "```",
        "",
        "---",
        "",
        "## PART 1: 11-LEVEL DAILY NET PROFIT LADDER (`₹1/DAY` -> `₹1,00,000/DAY`)",
        "",
        "### A. Mathematical Target Ladder & Dual-Vehicle Unit-Economics Solver",
        "| Level | Label | Daily Net Target | Monthly (30d) | Annual (365d) | USD/Day | AI Agency Units (₹15k/mo) | Global SaaS Subs ($49/mo) |",
        "|---:|---|---:|---:|---:|---:|---:|---:|",
    ]
    for lvl, ag, saas in zip(PROFIT_LADDER_LEVELS, ladder_agency, ladder_global_saas):
        lines.append(
            f"| {lvl.level} | {lvl.label} | ₹{lvl.daily_net_profit_inr:,.0f} | ₹{lvl.monthly_30d_equivalent_inr:,.0f} | "
            f"₹{lvl.annual_365d_equivalent_inr:,.0f} | \\${lvl.usd_per_day_ref:,.2f} | "
            f"{ag.required_monthly_units:,} (₹{ag.required_monthly_revenue_inr:,.0f}/mo) | "
            f"{saas.required_monthly_units:,} (₹{saas.required_monthly_revenue_inr:,.0f}/mo) |"
        )

    lines.extend(
        [
            "",
            "### B. Exact Tax & Currency Leverage Highlights (FY 2026–27)",
            f"- **Salaried ₹1L/Day Post-Tax Threshold:** Requires ₹5.89 Cr/yr gross → tax ₹{tax_sal_589['total_tax_inr']:,.0f} ({tax_sal_589['effective_tax_rate_pct']}%) → ₹{tax_sal_589['annual_net_after_tax_inr']:,.0f}/yr net.",
            f"- **Section 44ADA ₹75L Digital Receipts:** Taxable profit ₹{tax_44ada_75['deemed_taxable_profit_inr']:,.0f} → tax ₹{tax_44ada_75['total_tax_inr']:,.0f} ({tax_44ada_75['effective_tax_on_gross_pct']}%) → ₹{tax_44ada_75['net_after_tax_inr']:,.0f}/yr net.",
            f"- **Section 115BAA Pvt Ltd (25.17%):** ₹{corp_134k['profit_before_tax_inr']:,.0f}/day pre-tax profit → ₹{corp_134k['profit_after_tax_inr']:,.0f}/day retained post-tax.",
            "- **₹1,00,000 Purchasing Power Equivalents:** "
            + " | ".join(f"{k}: {v['foreign_amount']:,.2f} (PPP ₹{v['ppp_adjusted_inr_equivalent']:,.0f})" for k, v in fx_1l["equivalents"].items()),
            "",
            "---",
            "",
            f"## PART 2: ALL 6 GLOBAL INCOME UNIVERSES (`{len(GLOBAL_MONEY_UNIVERSE)}` MECHANISMS) & 3 GEOGRAPHIES",
            "",
            "| ID | Universe | Mechanism | Who Pays | Margin Band | Auto % | Capital Needed |",
            "|---|---|---|---|---|---:|---|",
        ]
    )
    for m in GLOBAL_MONEY_UNIVERSE:
        lines.append(f"| `{m.mechanism_id}` | `{m.universe.value}` | {m.name} | {m.who_pays} | {m.gross_margin_band_pct} | {m.automation_potential_pct}% | {m.startup_capital_band_inr} |")

    lines.extend(["", "### Geographical Markets (Bengaluru, India, 11 Global Hubs)"])
    for geo in GEOGRAPHY_PROFILES.values():
        lines.append(f"- **{geo.title}**: Ceiling `{geo.solo_daily_profit_ceiling_inr}` · Ticket `{geo.typical_b2b_ticket_range}` · Hubs: {', '.join(geo.neighborhood_or_hub_clusters)}")

    lines.extend(["", "| Country | Currency | FX (INR) | Avg B2B SaaS ARPU (USD) | Remote Eng Daily (USD) | PPP Multiplier |", "|---|---|---:|---:|---:|---:|"])
    for c in GLOBAL_COUNTRY_COMPARISONS:
        lines.append(f"| {c['country']} | {c['currency']} | {c['fx_inr']} | \\${c['avg_b2b_saas_arpu_usd']} | \\${c['remote_eng_daily_usd']} | {c['ppp_multiplier_vs_india']}x |")

    lines.extend(["", "---", "", f"## PART 3: EVERYBODY'S DAILY INCOME & COMPENSATION BENCHMARKS (`{len(BENCHMARK_RECORDS)}` PROFILES)", "", "| ID | Persona | Role | City / Country | Gross/Yr (INR) | Take-Home/Mo (INR) | Daily Net (INR) | Source |", "|---|---|---|---|---:|---:|---:|---|"])
    for b in BENCHMARK_RECORDS:
        lines.append(f"| `{b.benchmark_id}` | {b.persona_category} | {b.role_title} | {b.city}, {b.country} | ₹{b.annual_ctc_or_gross_inr:,.0f} | ₹{b.estimated_monthly_take_home_inr:,.0f} | **₹{b.daily_equivalent_inr:,.0f}** | {b.source} |")

    lines.extend(["", "---", "", f"## PART 4: RANKED OPPORTUNITIES (`{len(ranked)}`) & REJECTED IDEAS AUDIT", "", "| Rank ID | Score | Opportunity | Net Margin | Days to Cash | Startup Cap | BBA Fit |", "|---|---:|---|---:|---:|---:|---|"])
    for o in ranked:
        lines.append(f"| `{o.opportunity_id}` | **{o.opportunity_score}** | {o.title} | {o.net_margin_pct}% | {o.time_to_first_payment_days}d | ₹{o.startup_capital_inr:,.0f} | {o.bba_ib_fit_reason} |")

    lines.extend(["", "### Weak / Rejected Ideas (Do Not Waste Capital Here)"])
    for r in rejected:
        lines.append(f"- **REJECTED: {r.idea}** — *Flaw:* {r.unit_economics_flaw} *Risk:* {r.risk_warning}")

    lines.extend(["", "---", "", "## PART 5: 7-STAGE LADDER, PERSONAL ROADMAP (7D–12M), PORTFOLIO & DAILY OS", ""])
    for st in EXECUTION_STAGES_7:
        lines.append(f"- **Stage {st.stage} (₹{st.min_daily_inr:,.0f}–₹{st.max_daily_inr:,.0f}/day):** {st.name} | Sales: {st.required_sales_per_month} | Bottleneck: {st.bottlenecks}")
    lines.append("")
    for hz in build_personal_roadmap():
        lines.append(f"- **{hz['horizon']} ({hz['target_daily_net_inr']}):** {hz['title']} — {'; '.join(hz['objectives'])}")
    lines.append("")
    lines.append(f"- **Portfolio Strategy:** {build_portfolio_strategy()['strategy_name']}")
    lines.append("- **Daily OS Blocks:** " + " | ".join(f"{b['time_ist']} {b['action']}" for b in build_daily_operating_system()["blocks"]))
    lines.append("- **First 48h Action Plan:** " + " ".join(build_first_revenue_action_plan()["steps"]))

    lines.extend(["", "---", "", "## PART 6: 24 BUSINESS-OPS WORKFLOWS & ANTIGRAVITY AUTOMATION PACK", "", "| ID | Workflow | Category | Trigger | Cron | Setup / Maint (INR) | HITL Gate |", "|---|---|---|---|---|---:|---|"])
    for w in wfs:
        gate_txt = f"YES ({w.human_gate_reason})" if w.requires_human_approval else "AUTO_SANDBOX"
        lines.append(f"| `{w.workflow_id}` | {w.name} | {w.category} | `{w.trigger_type}` | `{w.cron_schedule}` | ₹{w.setup_cost_inr:,.0f} / ₹{w.monthly_maintenance_inr:,.0f} | {gate_txt} |")

    lines.extend(["", "### Antigravity `run_workflow` Fan-Out Script", "```python", ag_pack["run_workflow_script"].rstrip(), "```"])

    if include_apex_codex:
        from omniverse.omega_atlas.apex_billion_prompt import (
            compile_apex_billion_prompt,
        )

        apex_md = compile_apex_billion_prompt(fmt="markdown")["content"]
        lines.extend(["", "---", "", "## PART 7+: UNIFIED OMNIVERSE V1,000,000,000.0 ATLAS-APEX & BENGALURU V200M CODEX", "", apex_md])

    return "\n".join(lines) + "\n"


def _build_xml(include_apex_codex: bool = False) -> str:
    ranked = OpportunityDatabase().rank_opportunities()
    arch = BusinessAutomationArchitect()
    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<global_money_antigravity_master_prompt version="{GLOBAL_MONEY_XML_VERSION}" as_of="{AS_OF_DATE_TAX_FX}">',
        "  <profit_ladder_11>",
    ]
    for lvl in PROFIT_LADDER_LEVELS:
        parts.append(
            f'    <level id="{lvl.level}" daily_inr="{lvl.daily_net_profit_inr}" monthly_inr="{lvl.monthly_30d_equivalent_inr}" annual_inr="{lvl.annual_365d_equivalent_inr}">{xml_escape(lvl.label)}</level>'
        )
    parts.append("  </profit_ladder_11>")
    parts.append(f'  <mechanisms count="{len(GLOBAL_MONEY_UNIVERSE)}">')
    for m in GLOBAL_MONEY_UNIVERSE:
        parts.append(f'    <mechanism id="{m.mechanism_id}" universe="{xml_escape(m.universe.value)}" auto_pct="{m.automation_potential_pct}">{xml_escape(m.name)}</mechanism>')
    parts.append("  </mechanisms>")
    parts.append(f'  <benchmarks count="{len(BENCHMARK_RECORDS)}">')
    for b in BENCHMARK_RECORDS:
        parts.append(f'    <benchmark id="{b.benchmark_id}" country="{xml_escape(b.country)}" daily_inr="{b.daily_equivalent_inr}">{xml_escape(b.role_title)}</benchmark>')
    parts.append("  </benchmarks>")
    parts.append(f'  <opportunities count="{len(ranked)}">')
    for o in ranked:
        parts.append(f'    <opportunity id="{o.opportunity_id}" score="{o.opportunity_score}">{xml_escape(o.title)}</opportunity>')
    parts.append("  </opportunities>")
    parts.append("  <workflows_24>")
    for w in arch.list_workflows():
        parts.append(f'    <workflow id="{w.workflow_id}" hitl="{str(w.requires_human_approval).lower()}" cron="{xml_escape(w.cron_schedule)}">{xml_escape(w.name)}</workflow>')
    parts.append("  </workflows_24>")

    if include_apex_codex:
        from omniverse.omega_atlas.apex_billion_prompt import (
            compile_apex_billion_prompt,
        )

        apex_xml = compile_apex_billion_prompt(fmt="xml")["content"]
        apex_inner = "\n".join(ln for ln in apex_xml.splitlines() if not ln.lstrip().startswith("<?xml"))
        parts.append(apex_inner)

    parts.append("</global_money_antigravity_master_prompt>")
    return "\n".join(parts) + "\n"


def compile_global_money_master_prompt(
    *,
    fmt: str = "markdown",
    include_apex_codex: bool = True,
) -> dict[str, Any]:
    """Compile the unified V2B Global Money Engine + Antigravity + V1B Apex Master Prompt."""
    norm = fmt.strip().lower()
    if norm in ("md", "markdown"):
        content = _build_markdown(include_apex_codex=include_apex_codex)
        out_fmt = "markdown"
    elif norm == "xml":
        content = _build_xml(include_apex_codex=include_apex_codex)
        out_fmt = "xml"
    else:
        raise ValueError(f"Unsupported fmt={fmt!r}; expected 'markdown' or 'xml'")

    raw = content.encode("utf-8")
    return {
        "version": GLOBAL_MONEY_PROMPT_VERSION,
        "format": out_fmt,
        "include_apex_codex": include_apex_codex,
        "line_count": content.count("\n"),
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def export_global_money_prompt_pack(
    *,
    prompts_dir: Path | str = Path("prompts"),
    root_dir: Path | str = Path("."),
    include_apex_codex: bool = True,
) -> dict[str, Any]:
    """Export validated Markdown and ElementTree-verified XML Global Money Master Prompts."""
    p_dir = Path(prompts_dir)
    r_dir = Path(root_dir)
    p_dir.mkdir(parents=True, exist_ok=True)
    r_dir.mkdir(parents=True, exist_ok=True)

    md_res = compile_global_money_master_prompt(fmt="markdown", include_apex_codex=include_apex_codex)
    xml_res = compile_global_money_master_prompt(fmt="xml", include_apex_codex=include_apex_codex)
    ET.fromstring(xml_res["content"])

    md_path = p_dir / "OMNIVERSE_V2B_GLOBAL_MONEY_ANTIGRAVITY_MASTER_PROMPT.md"
    xml_path = p_dir / "OMNIVERSE_V2B_GLOBAL_MONEY_ANTIGRAVITY_MASTER_PROMPT.xml"
    root_md = r_dir / "THE_SUPREME_V2B_GLOBAL_MONEY_ANTIGRAVITY_MASTER_PROMPT.md"

    md_path.write_text(md_res["content"], encoding="utf-8")
    xml_path.write_text(xml_res["content"], encoding="utf-8")
    root_md.write_text(md_res["content"], encoding="utf-8")

    return {
        "version": GLOBAL_MONEY_PROMPT_VERSION,
        "markdown_bytes": md_res["byte_count"],
        "markdown_sha256": md_res["sha256"],
        "xml_bytes": xml_res["byte_count"],
        "xml_sha256": xml_res["sha256"],
        "files": [str(md_path.resolve()), str(xml_path.resolve()), str(root_md.resolve())],
    }
