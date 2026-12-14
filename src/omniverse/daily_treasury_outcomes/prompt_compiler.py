"""Supreme V14B & Standalone Portable Global Incomes, Outcomes & Daily Treasury Prompt Compiler (ADR-0020)."""

from __future__ import annotations

import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as _xml_escape

from omniverse.daily_treasury_outcomes.catalog import (
    list_all_global_incomes_and_outcomes,
)
from omniverse.daily_treasury_outcomes.engine import (
    V14B_VERSION_TAG,
    DailyTreasuryOutcomesEngine,
)
from omniverse.global_money.tax_fx import DEFAULT_FX_RATES_INR

REPO_ROOT = Path(__file__).resolve().parents[3]


def _xe(text: str) -> str:
    return _xml_escape(text, {'"': "&quot;", "'": "&apos;"})


def _source_root(repo_root: Path | None) -> Path:
    if repo_root is not None and (repo_root / "src" / "omniverse" / "daily_treasury_outcomes").is_dir():
        return repo_root.resolve()
    return REPO_ROOT


def compile_standalone_portable_incomes_outcomes_prompt(repo_root: Path | None = None) -> dict[str, Any]:
    """Compile a crisp, self-contained 12KB-150KB portable Daily Incomes, Outcomes & Cashflow Execution System Prompt."""
    src_root = _source_root(repo_root)
    cat = list_all_global_incomes_and_outcomes()
    eng = DailyTreasuryOutcomesEngine(repo_root=src_root)
    plan_5k = eng.build_daily_money_execution_plan(target_daily_inr=5_000.0, hitl_approved=False)

    sections: list[str] = [
        f"# PROJECT OMEGA V14B — PORTABLE GLOBAL INCOMES, OUTCOMES & DAILY TREASURY SYSTEM PROMPT ({V14B_VERSION_TAG})",
        "",
        "## 0. NON-NEGOTIABLE TRUTH, ACCOUNTING & SECURITY INVARIANTS",
        "1. **`Reconciled Collected Revenue` vs `Pipeline Value`**: NEVER label forecasts, proposals, unpaid invoices, or `SANDBOX_SIMULATION` test ledger entries as settled cash. `real_settled_revenue_inr = 0.0` until bank-verified settlement.",
        "2. **Zero Speculative Guarantees**: Reject any 'guaranteed trading return', martingale, casino arbitrage, or fake-urgency scam. Income comes strictly from measurable value exchanged with paying customers or productive assets.",
        "3. **`SecurityGovernor` & `PendingActionsQueue` HITL Gate**: Live bank transfers, broker trades, and external outreach blasts MUST pause at `GATED_PENDING_APPROVAL` for explicit human sign-off.",
        "4. **Outcome-First Monetization Rule**: Every high-margin income offer must compress client payback (`<= 60 days`), reduce DSO (`<= 14 days`), eliminate GST export lockups (`0% GST LUT`), and route inference/cloud COGS cleanly.",
        "",
        "## 1. HISTORICAL TO FUTURE INCOME EVOLUTION (18 CANONICAL ARCHETYPES)",
        "| ID | Era | Window | Archetype | Settlement Rail | Unit Economics Lever | Gross Margin | Cycle |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for inc in cat["incomes_evolution_18"]:
        sections.append(
            f"| {inc['archetype_id']} | {inc['era']} | {inc['era_window']} | {inc['title']} | {inc['settlement_rail']} | {inc['unit_economics_lever']} | {inc['typical_gross_margin_band_pct']} | {inc['working_capital_cycle_days']}d |"
        )

    sections.extend(
        [
            "",
            "## 2. PAST / PRESENT / FUTURE OUTCOMES & LEAKAGE MATRIX (18 MODELS)",
            "| ID | Era | Direction | Title | Quantified Formula | Target Benchmark |",
            "|---|---|---|---|---|---|",
        ]
    )
    for out_item in cat["outcomes_matrix_18"]:
        sections.append(
            f"| {out_item['outcome_id']} | {out_item['era']} | {out_item['financial_impact_direction']} | {out_item['title']} | `{out_item['quantified_formula']}` | {out_item['target_benchmark']} |"
        )

    sections.extend(
        [
            "",
            "## 3. 11-LEVEL PROFIT LADDER (INR 1/DAY TO INR 1,00,000/DAY)",
            "| Level | Label | Daily Target (INR) | Monthly (30d) | Annual (365d) | USD/Day Ref |",
            "|---|---|---|---|---|---|",
        ]
    )
    for lvl in cat["profit_ladder_11"]:
        sections.append(
            f"| L{lvl['level']} | {lvl['label']} | INR {lvl['daily_net_profit_inr']:,.0f} | INR {lvl['monthly_30d_equivalent_inr']:,.0f} | INR {lvl['annual_365d_equivalent_inr']:,.0f} | ${lvl['usd_per_day_ref']:,.2f} |"
        )

    sections.extend(
        [
            "",
            "## 4. DAILY EXECUTION OPERATING CADENCE (TARGET: INR 5,000/DAY SCALABLE TO INR 1,00,000/DAY)",
        ]
    )
    for step in plan_5k["daily_action_steps"]:
        gate_txt = " [SecurityGovernor HITL Gate]" if step["hitl_required"] else ""
        sections.append(
            f"- **Step {step['step']} ({step['window']} — {step['phase']}{gate_txt})**: {step['action']}"
        )

    sections.extend(
        [
            "",
            "## 5. TOP NON-SPECULATIVE GLOBAL MONEY MECHANISMS (74 TOTAL AVAILABLE)",
            "| ID | Universe | Name | Value Created | Margin Band | Auto% |",
            "|---|---|---|---|---|---|",
        ]
    )
    for m in cat["global_money_universe_74"]:
        sections.append(
            f"| {m['mechanism_id']} | {m['universe']} | {m['name']} | {m['value_created']} | {m['gross_margin_band_pct']} | {m['automation_potential_pct']}% |"
        )

    sections.extend(
        [
            "",
            "## 6. INDIA FY26-27 TAX, 44ADA, GST LUT 0% & GLOBAL FX REFERENCE",
            "- **87A Rebate & New Regime**: Zero tax up to INR 12L taxable (plus 75k salaried std deduction) with marginal relief just above 12L.",
            "- **Section 44ADA Presumptive Taxation**: Eligible professionals <= INR 75L (>=95% digital receipts) declare 50% deemed profit cleanly.",
            "- **Export Services GST LUT 0%**: Software & B2B service exports under LUT charge 0% GST, preventing 18% working-capital lockup.",
            "- **FX Reference Table**: "
            + ", ".join(f"{k}=INR {v['rate_inr']} (PPP {v['ppp_factor']}x)" for k, v in DEFAULT_FX_RATES_INR.items()),
            "",
            "## 7. VERIFICATION PROTOCOL",
            "Run `python -m omniverse.cli daily-treasury --build-everything --export-prompt --verify` to verify SQLite double-entry separation, 18 income modules, /daily-treasury War Room HTML, and SHA-256 manifest.",
        ]
    )

    content = "\n".join(sections)
    raw = content.encode()
    return {
        "version": V14B_VERSION_TAG,
        "format": "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def _collect_v14b_source_modules(src_root: Path) -> list[tuple[str, str]]:
    rels = [
        "docs/adr/0020-global-incomes-outcomes-daily-treasury-v14b.md",
        "docs/adr/0009-global-money-engine.md",
        "src/omniverse/daily_treasury_outcomes/__init__.py",
        "src/omniverse/daily_treasury_outcomes/catalog.py",
        "src/omniverse/daily_treasury_outcomes/engine.py",
        "src/omniverse/daily_treasury_outcomes/prompt_compiler.py",
        "src/omniverse/api/routes/daily_treasury.py",
        ".agents/skills/daily-incomes-outcomes/SKILL.md",
        ".agents/skills/daily-incomes-outcomes/scripts/run_skill.py",
        "src/omniverse/global_money/__init__.py",
        "src/omniverse/global_money/models.py",
        "src/omniverse/global_money/calculator.py",
        "src/omniverse/global_money/tax_fx.py",
        "src/omniverse/global_money/universe_and_geo.py",
    ]
    gm_dir = src_root / "src" / "omniverse" / "global_money"
    if gm_dir.is_dir():
        for py in sorted(gm_dir.glob("*.py")):
            rel = f"src/omniverse/global_money/{py.name}"
            if rel not in rels:
                rels.append(rel)

    out: list[tuple[str, str]] = []
    for rel in rels:
        fp = src_root / rel
        if fp.is_file():
            out.append((rel, fp.read_text(encoding="utf-8", errors="replace")))
    return out


def _load_v13b_lineage_content(*, fmt: str, src_root: Path) -> str:
    """Load validated V13B exported prompt when available locally, else compile live from V13B compiler."""
    prompts_dir = src_root / "prompts"
    if fmt == "xml":
        cached = prompts_dir / "OMNIVERSE_V13B_QA_WORKFLOW_PROMPT.xml"
        min_bytes = 8_500_000
    else:
        cached = prompts_dir / "OMNIVERSE_V13B_QA_WORKFLOW_PROMPT.md"
        min_bytes = 2_500_000

    if cached.is_file() and cached.stat().st_size >= min_bytes:
        text = cached.read_text(encoding="utf-8", errors="replace")
        if (
            "V13,000,000,000.0-QUESTION-BANK-WORKFLOW-AUTOMATION-OMNIVERSE" in text
            and "V12,000,000,000.0-TRILLION-CONGLOMERATE-CORPUS-OMNIVERSE" in text
        ):
            return text

    from omniverse.qa_workflow_os.prompt_compiler import compile_v13b_qa_workflow_prompt

    return compile_v13b_qa_workflow_prompt(fmt=fmt, repo_root=src_root)["content"]


def _build_markdown(repo_root: Path | None = None) -> str:
    src_root = _source_root(repo_root)
    portable = compile_standalone_portable_incomes_outcomes_prompt(repo_root=src_root)
    v13b_md = _load_v13b_lineage_content(fmt="markdown", src_root=src_root)
    modules = _collect_v14b_source_modules(src_root)

    lines: list[str] = [
        f"# PROJECT OMEGA V14B — SUPREME GLOBAL INCOMES, OUTCOMES & DAILY TREASURY PROMPT ({V14B_VERSION_TAG})",
        "",
        "Composed atop V1B..V13B (`V13,000,000,000.0-QUESTION-BANK-WORKFLOW-AUTOMATION-OMNIVERSE` & `V12,000,000,000.0-TRILLION-CONGLOMERATE-CORPUS-OMNIVERSE`).",
        "",
        portable["content"],
        "",
        "## V14B COMPLETE DAILY TREASURY & GLOBAL MONEY SOURCE MODULES",
    ]
    for rel, code in modules:
        lang = "markdown" if rel.endswith(".md") else "python"
        lines.append(f"### MODULE: `{rel}`")
        lines.append(f"```{lang}")
        lines.append(code)
        lines.append("```")
        lines.append("")

    lines.append("---")
    lines.append("## EMBEDDED V13B COMPLETE LINEAGE (V13B -> V12B -> ... -> V1B)")
    lines.append(v13b_md)
    return "\n".join(lines)


def _build_xml(repo_root: Path | None = None) -> str:
    src_root = _source_root(repo_root)
    cat = list_all_global_incomes_and_outcomes()
    portable = compile_standalone_portable_incomes_outcomes_prompt(repo_root=src_root)
    v13b_xml = _load_v13b_lineage_content(fmt="xml", src_root=src_root)
    modules = _collect_v14b_source_modules(src_root)

    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<omniverse_v14b_daily_treasury_prompt version="{_xe(V14B_VERSION_TAG)}">',
        "  <accounting_and_security_invariants>",
        "    <invariant name=\"Reconciled Collected Revenue\">Strictly separated from Pipeline Value and SANDBOX_SIMULATION.</invariant>",
        "    <invariant name=\"SecurityGovernor\">PendingActionsQueue HITL gating mandatory before live outreach blasts or capital transfers.</invariant>",
        "    <invariant name=\"ZeroSpeculativeGuarantees\">true</invariant>",
        "  </accounting_and_security_invariants>",
        f"  <portable_incomes_outcomes_prompt>{_xe(portable['content'])}</portable_incomes_outcomes_prompt>",
        "  <incomes_evolution_18>",
    ]
    for inc in cat["incomes_evolution_18"]:
        parts.append(
            f'    <income id="{_xe(inc["archetype_id"])}" era="{_xe(inc["era"])}" margin="{_xe(inc["typical_gross_margin_band_pct"])}" cycle_days="{inc["working_capital_cycle_days"]}">{_xe(inc["title"])} | {_xe(inc["settlement_rail"])}</income>'
        )
    parts.append("  </incomes_evolution_18>")

    parts.append("  <outcomes_matrix_18>")
    for out_item in cat["outcomes_matrix_18"]:
        parts.append(
            f'    <outcome id="{_xe(out_item["outcome_id"])}" era="{_xe(out_item["era"])}" direction="{_xe(out_item["financial_impact_direction"])}">{_xe(out_item["title"])} | {_xe(out_item["quantified_formula"])}</outcome>'
        )
    parts.append("  </outcomes_matrix_18>")

    parts.append("  <global_money_universe_74>")
    for m in cat["global_money_universe_74"]:
        parts.append(
            f'    <mechanism id="{_xe(m["mechanism_id"])}" universe="{_xe(m["universe"])}" margin="{_xe(m["gross_margin_band_pct"])}" auto_pct="{m["automation_potential_pct"]}">{_xe(m["name"])} :: {_xe(m["value_created"])}</mechanism>'
        )
    parts.append("  </global_money_universe_74>")

    parts.append("  <v14b_modules>")
    for rel, code in modules:
        parts.append(f'    <module path="{_xe(rel)}">{_xe(code)}</module>')
    parts.append("  </v14b_modules>")
    parts.append(f"  <embedded_v13b_complete>{_xe(v13b_xml)}</embedded_v13b_complete>")
    parts.append("</omniverse_v14b_daily_treasury_prompt>")

    xml_text = "\n".join(parts)
    ET.fromstring(xml_text)
    return xml_text


def compile_v14b_daily_treasury_prompt(
    fmt: str = "markdown",
    repo_root: Path | None = None,
) -> dict[str, Any]:
    """Compile the supreme V14B Daily Treasury & Global Incomes/Outcomes Prompt in Markdown or validated XML."""
    norm = fmt.strip().lower()
    if norm not in {"markdown", "md", "xml"}:
        raise ValueError(f"Unsupported format: {fmt}")
    content = _build_xml(repo_root=repo_root) if norm == "xml" else _build_markdown(repo_root=repo_root)
    raw = content.encode()
    return {
        "version": V14B_VERSION_TAG,
        "format": "xml" if norm == "xml" else "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def export_v14b_daily_treasury_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    """Export all 4 V14B prompt files (MD mega, XML mega, root supreme MD & portable system prompt)."""
    out_root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = out_root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    md = compile_v14b_daily_treasury_prompt(fmt="markdown", repo_root=out_root)
    xml_out = compile_v14b_daily_treasury_prompt(fmt="xml", repo_root=out_root)
    portable = compile_standalone_portable_incomes_outcomes_prompt(repo_root=out_root)

    md_path = prompts_dir / "OMNIVERSE_V14B_DAILY_TREASURY_PROMPT.md"
    xml_path = prompts_dir / "OMNIVERSE_V14B_DAILY_TREASURY_PROMPT.xml"
    root_md = out_root / "THE_SUPREME_V14B_DAILY_TREASURY_MASTER_PROMPT.md"
    portable_path = prompts_dir / "THE_CLEAN_PORTABLE_INCOMES_OUTCOMES_PROMPT.md"

    md_path.write_text(md["content"], encoding="utf-8")
    xml_path.write_text(xml_out["content"], encoding="utf-8")
    root_md.write_text(md["content"], encoding="utf-8")
    portable_path.write_text(portable["content"], encoding="utf-8")

    return {
        "version": V14B_VERSION_TAG,
        "markdown_bytes": md["byte_count"],
        "xml_bytes": xml_out["byte_count"],
        "portable_bytes": portable["byte_count"],
        "markdown_sha256": md["sha256"],
        "xml_sha256": xml_out["sha256"],
        "portable_sha256": portable["sha256"],
        "files": [str(md_path), str(xml_path), str(root_md), str(portable_path)],
    }


__all__ = [
    "V14B_VERSION_TAG",
    "compile_standalone_portable_incomes_outcomes_prompt",
    "compile_v14b_daily_treasury_prompt",
    "export_v14b_daily_treasury_prompt_pack",
]
