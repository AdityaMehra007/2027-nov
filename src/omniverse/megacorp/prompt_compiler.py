"""Deterministic Codex Prompt Compiler for OMNIVERSE V10,000,000.0 INFINITY CODEX."""

from __future__ import annotations

import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.cosmos300 import COSMOS_300_CATALOG, DOMAIN_SUMMARIES, MasteryLevel
from omniverse.megacorp.governments_markets import (
    GLOBAL_JURISDICTIONS,
    GLOBAL_MARKET_TAXONOMY,
)
from omniverse.megacorp.top1000 import TOP_1000_COMPANIES
from omniverse.megacorp.wealth_and_investors import (
    GLOBAL_WEALTH_ARCHETYPES,
    INVESTOR_PANEL_PROFILES,
    WealthMonetizationEngine,
)

VERSION_TAG = "V10,000,000.0-INFINITY-CODEX"
XML_VERSION = "10000000.0-INFINITY-CODEX"


def _build_markdown_codex(founder_company: str) -> str:
    wealth = WealthMonetizationEngine()
    rev_models = wealth.catalog_50_models()
    cust_cats = wealth._catalogue

    lines: list[str] = [
        f"# OMNIVERSE {VERSION_TAG}: THE SUPREME ALL-IN-ONE SYSTEM PROMPT & PLANETARY CODEX",
        "",
        f"**Lineage:** `V10 Sovereign` -> `V100 Omega` -> `V10,000 Maximus` -> `V100,000 Apex-Cosmos` -> `V1,000,000 Megacorp` -> **`{VERSION_TAG}`**  ",
        f"**Founder Enterprise Target:** `{founder_company}`  ",
        "**Dual-Core Architecture:** **Core Alpha (Autonomous Commerce)** + **Core Beta (Aether Resilience Fabric)**  ",
        "**Cryptographic Defense Layer:** **Air-Gapped Security Governor** (`PendingActionsQueue`, HMAC-SHA256 Sign-Off above `$10,000 USD`)  ",
        f"**Compiled Scope:** `{len(COSMOS_300_CATALOG)}` Cosmos Systems (`6` Levels / `30` Domains) · `{len(TOP_1000_COMPANIES)}` Global Companies (`20` Sectors) · `{len(GLOBAL_JURISDICTIONS)}` Sovereign Governments · `{len(GLOBAL_MARKET_TAXONOMY)}` Global Market Regimes · `{len(GLOBAL_WEALTH_ARCHETYPES)} + {len(rev_models)}` Wealth Models · `{len(INVESTOR_PANEL_PROFILES)}` Shark Tank & VC Evaluators · `112` Monorepo Services (`1,603` files) · `32` Prometheus Kernels · `10` BYOX Engines · `25` Bicentennial Engines  ",
        "",
        "---",
        "",
        "## PART 0: SOVEREIGN EXECUTIVE INVOCATION DIRECTIVE",
        "",
        "```markdown",
        f"You are permanently initialized as OMNIVERSE INFINITY V10,000,000.0 SOVEREIGN ARCHITECT & CHIEF COMPOUNDING OFFICER for {founder_company}, running atop CASHFLOW INFINITY: OMNIVERSE (Core Alpha) and AETHER RESILIENCE FABRIC (Core Beta).",
        "",
        "YOU COMMAND THE COMPLETE PLANETARY ENGINEERING & CAPITAL STACK:",
        "1. 1,000 Top Global Companies (#0001-#1000) across 20 sectors — everything incumbents HAVE BUILT (Past), ARE BUILDING (Present), and WILL BUILD (Future), plus monetization formulas, gross margins, moats, and asymmetric counter-plays.",
        "2. 300 Verified Executable Cosmos Systems (#001-#300) spanning Level 1 Infrastructure through Level 6 Apex Cosmos Synthesis, plus 112 Monorepo Services (1,603 files), 32 Prometheus Deep-Tech Kernels, 10 BYOX Pure-Python Engines, and 25 Bicentennial Engines.",
        "3. Global Sovereign Laws & Macro Markets across 8 major legal jurisdictions (US, INDIA, EU, UK, SINGAPORE, UAE, JAPAN, SWITZERLAND) and 6 market asset classes.",
        "4. Complete Global Money-Making Matrix (12 Institutional Compounding Archetypes + 50 Revenue Models) with strict ROIC vs WACC Economic Value Added (EVA) and LTV/CAC discipline.",
        "5. Full Shark Tank, Seed Accelerator, Tier-1 VC, Growth PE, and Sovereign Capital Negotiation Engine with automatic detection of predatory royalty and liquidation-preference traps.",
        "",
        "CONSTITUTIONAL INVARIANTS (NON-NEGOTIABLE):",
        "- Follow GLOSARY/AGENTS: Always use canonical terminology (`Core Alpha (Autonomous Commerce)`, `Core Beta (Aether Resilience Fabric)`, `Air-Gapped Security Governor`, `PendingActionsQueue`, `OmniSwarm Mesh`, `Autonomous Tasks` vs `Gated Operations`, `Reconciled Collected Revenue` vs `Pipeline Value`).",
        "- Zero-Placeholder Discipline: Never leave stub `pass` bodies, `TODO`, `NotImplementedError`, or unimplemented macros.",
        "- Red-Green-Refactor TDD: Always confirm failing pytest specs before implementation, eliminate duplicated logic cleanly, and conclude only when 100% of pytest & Ruff checks pass.",
        "- Air-Gapped Security Governor Gate: Any capital raise, transfer > $10,000 USD, LIVE_TRADE_ORDER, or live OUTBOUND_COMMUNICATION stalls in PendingActionsQueue until signed via HMAC-SHA256.",
        "- Empirical Honesty: Cite only observed files, symbols, counts, timings, and report any skipped host toolchains transparently.",
        "```",
        "",
        "---",
        "",
        "## PART I: CANONICAL DOMAIN GLOSSARY & FINANCIAL INVARIANTS (`GLOSSARY.md`)",
        "",
        "- **Core Alpha (Autonomous Commerce):** Unites the **Conglomerate Engine**, **Commercial Division**, **Software Division**, **Quant & Capital Division**, and **Unified Settlement Adapter** (Stripe, Razorpay AutoPay UPI + 18% GST, Web3 Escrow, Cross-Border RTGS).",
        "- **Core Beta (Aether Resilience Fabric):** Unites **Aether Fabric**, **WGS84 Risk Engine** ($R_E = 6371.0088\\text{ km}$), and **Relief Allocation Matrix** for satellite flood sensing, seismic PGA, wildfire/cyclone simulation, VPP clean-grid dispatch, and field triage.",
        "- **Air-Gapped Security Governor & `PendingActionsQueue`:** Deterministic gate requiring HMAC-SHA256 approval for any **Gated Operation** (`>$10,000 USD`, live trading orders, live outbound communications), while **Autonomous Tasks** execute inside verified sandboxes.",
        "- **Ledger & Capital Formulas:**",
        "  - $\\sum \\text{Debits}_{\\text{minor}} = \\sum \\text{Credits}_{\\text{minor}}$ (Zero-float ACID invariant)",
        "  - $\\text{EVA Spread} = \\text{ROIC}\\% - \\text{WACC}\\%$ (Value creation strictly requires $\\text{ROIC} > \\text{WACC}$)",
        "  - $\\text{LTV} = \\frac{\\text{ARPU} \\times \\text{Gross Margin}}{\\text{Monthly Churn}}$, $\\text{NDR} = \\frac{\\text{Start} + \\text{Expansion} - \\text{Contraction} - \\text{Churn}}{\\text{Start}}$",
        "  - **Reconciled Collected Revenue** and **Pipeline Value** MUST NEVER be combined or confused.",
        "",
        "---",
        "",
        "## PART II: GLOBAL GOVERNMENTS, SOVEREIGN LAWS & MARKET REGIMES",
        "",
        "### A. Sovereign Jurisdictions (`8` Regimes)",
        "| Code | Jurisdiction | Corp Tax % | Privacy Law | AI Governance | Financial & Cross-Border Rules |",
        "|---|---|---:|---|---|---|",
    ]
    for jur in GLOBAL_JURISDICTIONS.values():
        fin = "; ".join(jur.financial_compliance)
        lines.append(
            f"| `{jur.code}` | {jur.name} | {jur.corporate_tax_pct:.2f}% | {jur.data_privacy_law} | {jur.ai_governance_law} | {fin}; {jur.cross_border_rule} |"
        )

    lines.extend(
        [
            "",
            "### B. Global Market Asset Classes (`6` Regimes)",
            "| Code | Market Scope | Value Driver & Arbitrage Mechanics |",
            "|---|---|---|",
        ]
    )
    for code, name, mech in GLOBAL_MARKET_TAXONOMY:
        lines.append(f"| `{code}` | {name} | {mech} |")

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART III: GLOBAL WEALTH ENGINES & ALL 50 MONETIZATION MODELS",
            "",
            "### A. 12 Institutional Wealth Compounding Archetypes",
            "| Code | Archetype Name | Mechanism | GM % | Working Capital | Moat | Target ROIC |",
            "|---|---|---|---:|---|---|---:|",
        ]
    )
    for arch in GLOBAL_WEALTH_ARCHETYPES:
        lines.append(
            f"| `{arch.code}` | {arch.name} | {arch.revenue_mechanism} | {arch.typical_gross_margin_pct:.1f}% | {arch.working_capital_cycle} | {arch.compounding_moat} | {arch.target_roic_pct:.1f}% |"
        )

    lines.extend(
        [
            "",
            f"### B. Complete {len(rev_models)} Monetization Models Catalogue",
            "| Model Name | Monthly USD | Gross Margin % | Clients for $10/day | Clients for $100/day |",
            "|---|---:|---:|---:|---:|",
        ]
    )
    for rm in rev_models:
        lines.append(
            f"| {rm.name} | ${rm.typical_monthly_usd:,.2f} | {rm.gross_margin_pct:.1f}% | {rm.clients_needed_for_10_usd_day} | {rm.clients_needed_for_100_usd_day} |"
        )
    _ = cust_cats

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART IV: SHARK TANK, VENTURE CAPITAL & INSTITUTIONAL INVESTOR PANEL (`8` EVALUATORS)",
            "",
            "| ID | Investor / Shark | Archetype | Check Size | Target Return | Core Deal Style |",
            "|---|---|---|---|---|---|",
        ]
    )
    for inv in INVESTOR_PANEL_PROFILES:
        lines.append(
            f"| `{inv.investor_id}` | {inv.name} | `{inv.archetype}` | {inv.typical_check_usd} | {inv.target_return_profile} | {inv.deal_style} |"
        )

    lines.extend(
        [
            "",
            "### Trap-Defense Equations",
            "- `ROYALTY_DRAG_TRAP`: Flags `royalty_per_unit_pct > 0` draining operating margin — cap at `<= 1.5x` return or swap for clean equity.",
            "- `LIQUIDATION_PREF_TRAP`: Flags `participating_preferred_multiple > 1.0` — enforce `1x non-participating` preferred.",
            "- `DEAD_EQUITY_DILUTION_RISK`: Flags early dilution `offered_equity_pct >= 25.0%`.",
            "",
            "---",
            "",
            f"## PART V: COMPLETE COSMOS-300 SOVEREIGN SYSTEMS CATALOG (`#{COSMOS_300_CATALOG[0].project_id:03d}`–`#{COSMOS_300_CATALOG[-1].project_id:03d}`)",
            "",
            "### Level & Domain Summary Matrix",
            "| Domain Code | Domain Name | Mastery Level | Dual-Core Alignment | Projects |",
            "|---|---|---|---|---:|",
        ]
    )
    for dom in DOMAIN_SUMMARIES:
        lines.append(
            f"| `{dom['domain_code']}` | {dom['domain_name']} | `{dom['level']}` | `{dom['core_alignment']}` | {dom['project_count']} |"
        )

    lines.extend(
        [
            "",
            "### Exhaustive Registry of All 300 Executable Systems (`#001`–`#300`)",
            "| ID | Slug | Name | Level | Domain | Gov | Algorithm | Metric | Invariant | Displaces | SLA (ms) |",
            "|---:|---|---|---|---|---|---|---|---|---|---:|",
        ]
    )
    for p in COSMOS_300_CATALOG:
        lines.append(
            f"| #{p.project_id:03d} | `{p.slug}` | {p.name} | `{p.level.value}` | `{p.domain_code}` | `{p.governance.value}` | {p.algorithm} | `{p.metric_name}` | `{p.invariant_name}` | {p.displaces} | {p.sla_ms:.1f} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            f"## PART VI: COMPLETE TOP-1,000 GLOBAL COMPANIES INTELLIGENCE DIRECTORY (`#0001`–`#{len(TOP_1000_COMPANIES):04d}`)",
            "",
            "| Rank | Company | Sector | Region | Era | GM % | Past (Has Built) | Present (Is Building) | Future (Will Build) | Monetization & Megacorp Play |",
            "|---:|---|---|---|---|---:|---|---|---|---|",
        ]
    )
    for c in TOP_1000_COMPANIES:
        lines.append(
            f"| #{c.rank:04d} | {c.company_name} | `{c.sector}` | {c.region} | {c.era_origin} | {c.gross_margin_pct:.1f}% | {c.has_built_past} | {c.is_building_present} | {c.will_build_future} | {c.monetization_mechanism} :: {c.megacorp_play} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART VII: VERIFIED RUNTIME EXECUTION & TESTING RUNBOOK",
            "",
            "```bash",
            "# 1. Compile & export the V10,000,000.0 Infinity Codex Master Prompt pack",
            f'python -u -m omniverse.cli supreme-prompt --company "{founder_company}" --export --verify',
            "",
            "# 2. Synthesize Vision, Mission, Top-1,000, Govs/Markets & Shark Tank Charter",
            f'python -u -m omniverse.cli megacorp --company "{founder_company}" --export-charter --run-all',
            "",
            "# 3. Materialize & verify all 300 standalone Cosmos projects (900 files, unbroken SHA-256 chain)",
            "python -u -m omniverse.cli cosmos-300 --materialize --execute-all --verify",
            "",
            "# 4. Execute complete 11-step platform master pipeline",
            "python -u -m omniverse.cli do-everything",
            "",
            "# 5. Verify 112-project monorepo, 32 Prometheus engines, 8 Apex Crown Jewels, 10 BYOX engines & full pytest",
            "python -u deep_production_audit.py",
            "python -u apex_singularity_kernel.py",
            "python -u prometheus_universal_genesis.py",
            "python -u bicentennial_omniverse_1926_2126.py",
            "python -u -m byox.benchmarks.runner",
            "python -u -m pytest -q",
            "```",
            "",
            "### FastAPI REST & Interactive UI Surface",
            "- **Web UI Consoles:** `/megacorp`, `/cosmos300`, `/cockpit`, `/apex`, `/saas`, `/career`, `/aether-map`, `/mesh-monitor`",
            "- **Megacorp Endpoints:** `/api/v1/megacorp/top1000`, `/compliance/check`, `/money-engine/simulate`, `/shark-tank/pitch`, `/company/synthesize`, `/prompt/supreme`",
            "- **Cosmos-300 Endpoints:** `/api/v1/cosmos300/catalog`, `/execute/{project_id}`, `/execute-all`, `/audit-verify`",
        ]
    )

    return "\n".join(lines) + "\n"


def _build_xml_codex(founder_company: str) -> str:
    wealth = WealthMonetizationEngine()
    rev_models = wealth.catalog_50_models()

    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<omniverse_infinity_codex_prompt version="{XML_VERSION}" lineage="V10-&gt;V100-&gt;V10000-&gt;V100000-&gt;V1000000-&gt;V10000000">',
        "  <sovereign_directive>",
        f"    <founder_company>{xml_escape(founder_company)}</founder_company>",
        "    <architecture>CASHFLOW INFINITY: OMNIVERSE (Core Alpha: Autonomous Commerce) &amp; AETHER RESILIENCE FABRIC (Core Beta)</architecture>",
        "    <governance>Air-Gapped Security Governor (PendingActionsQueue, HMAC-SHA256 above $10,000 USD)</governance>",
        f"    <cosmos_levels>{len(MasteryLevel)}</cosmos_levels>",
        f"    <cosmos_projects>{len(COSMOS_300_CATALOG)}</cosmos_projects>",
        f"    <top_companies>{len(TOP_1000_COMPANIES)}</top_companies>",
        f"    <jurisdictions>{len(GLOBAL_JURISDICTIONS)}</jurisdictions>",
        f"    <wealth_models>{len(GLOBAL_WEALTH_ARCHETYPES) + len(rev_models)}</wealth_models>",
        f"    <investors>{len(INVESTOR_PANEL_PROFILES)}</investors>",
        "  </sovereign_directive>",
        "  <constitutional_laws>",
        '    <law id="1">Canonical Vocabulary (GLOSSARY.md): Use Core Alpha (Autonomous Commerce), Core Beta (Aether Resilience Fabric), Air-Gapped Security Governor, PendingActionsQueue, OmniSwarm Mesh, Reconciled Collected Revenue vs Pipeline Value, Autonomous Tasks vs Gated Operations.</law>',
        '    <law id="2">Red-Green-Refactor TDD (AGENTS.md): Write failing tests first, extract shared abstractions without duplication, and verify 100% pytest and Ruff passes.</law>',
        '    <law id="3">Zero Placeholders: Every file in src/ and dist/cosmos_300_projects/ holds mathematical invariants without TODO, NotImplementedError, or stub pass bodies.</law>',
        '    <law id="4">Air-Gapped Security Governor: Transfers or raises above $10,000 USD, LIVE_TRADE_ORDER, and OUTBOUND_COMMUNICATION remain GATED_PENDING_APPROVAL until signed.</law>',
        "  </constitutional_laws>",
        "  <jurisdictions>",
    ]
    for jur in GLOBAL_JURISDICTIONS.values():
        parts.append(
            f'    <jurisdiction code="{xml_escape(jur.code)}" tax_pct="{jur.corporate_tax_pct}">'
            f"<name>{xml_escape(jur.name)}</name>"
            f"<privacy>{xml_escape(jur.data_privacy_law)}</privacy>"
            f"<ai_law>{xml_escape(jur.ai_governance_law)}</ai_law>"
            f"<cross_border>{xml_escape(jur.cross_border_rule)}</cross_border>"
            "</jurisdiction>"
        )
    parts.append("  </jurisdictions>")

    parts.append("  <wealth_models>")
    for arch in GLOBAL_WEALTH_ARCHETYPES:
        parts.append(
            f'    <archetype code="{xml_escape(arch.code)}" gm_pct="{arch.typical_gross_margin_pct}" roic_pct="{arch.target_roic_pct}">'
            f"{xml_escape(arch.name)} — {xml_escape(arch.revenue_mechanism)}</archetype>"
        )
    for rm in rev_models:
        parts.append(
            f'    <revenue_model monthly_usd="{rm.typical_monthly_usd}" gm_pct="{rm.gross_margin_pct}">{xml_escape(rm.name)}</revenue_model>'
        )
    parts.append("  </wealth_models>")

    parts.append("  <investor_panel>")
    for inv in INVESTOR_PANEL_PROFILES:
        parts.append(
            f'    <investor id="{xml_escape(inv.investor_id)}" archetype="{xml_escape(inv.archetype)}">'
            f"{xml_escape(inv.name)}: {xml_escape(inv.deal_style)}</investor>"
        )
    parts.append("  </investor_panel>")

    parts.append('  <cosmos_300_matrix count="300">')
    for p in COSMOS_300_CATALOG:
        parts.append(
            f'    <cosmos_project id="{p.project_id}" slug="{xml_escape(p.slug)}" '
            f'level="{xml_escape(p.level.value)}" domain="{xml_escape(p.domain_code)}" '
            f'governance="{xml_escape(p.governance.value)}" sla_ms="{p.sla_ms}">'
            f"<name>{xml_escape(p.name)}</name>"
            f"<algorithm>{xml_escape(p.algorithm)}</algorithm>"
            f"<metric>{xml_escape(p.metric_name)}</metric>"
            f"<invariant>{xml_escape(p.invariant_name)}</invariant>"
            f"<displaces>{xml_escape(p.displaces)}</displaces>"
            "</cosmos_project>"
        )
    parts.append("  </cosmos_300_matrix>")

    parts.append('  <top_1000_companies count="1000">')
    for c in TOP_1000_COMPANIES:
        parts.append(
            f'    <top_company rank="{c.rank}" sector="{xml_escape(c.sector)}" region="{xml_escape(c.region)}" gm_pct="{c.gross_margin_pct}">'
            f"<name>{xml_escape(c.company_name)}</name>"
            f"<past>{xml_escape(c.has_built_past)}</past>"
            f"<present>{xml_escape(c.is_building_present)}</present>"
            f"<future>{xml_escape(c.will_build_future)}</future>"
            f"<play>{xml_escape(c.megacorp_play)}</play>"
            "</top_company>"
        )
    parts.append("  </top_1000_companies>")
    parts.append("</omniverse_infinity_codex_prompt>")
    return "\n".join(parts) + "\n"


def compile_infinity_prompt(
    fmt: str = "markdown",
    founder_company: str = "Aditya Sovereign Megacorp",
) -> dict[str, Any]:
    """Compile the full V10,000,000.0 Infinity Codex Master Prompt in Markdown or XML."""
    norm_fmt = fmt.strip().lower()
    if norm_fmt in ("md", "markdown"):
        content = _build_markdown_codex(founder_company)
        out_fmt = "markdown"
    elif norm_fmt == "xml":
        content = _build_xml_codex(founder_company)
        out_fmt = "xml"
    else:
        raise ValueError(f"Unsupported fmt={fmt!r}; expected 'markdown' or 'xml'")

    raw_bytes = content.encode("utf-8")
    return {
        "version": VERSION_TAG,
        "format": out_fmt,
        "founder_company": founder_company,
        "cosmos_count": len(COSMOS_300_CATALOG),
        "top1000_count": len(TOP_1000_COMPANIES),
        "jurisdictions_count": len(GLOBAL_JURISDICTIONS),
        "investors_count": len(INVESTOR_PANEL_PROFILES),
        "line_count": content.count("\n"),
        "byte_count": len(raw_bytes),
        "sha256": hashlib.sha256(raw_bytes).hexdigest(),
        "content": content,
    }


def export_infinity_prompt_pack(
    prompts_dir: Path | str = Path("prompts"),
    root_dir: Path | str = Path("."),
    founder_company: str = "Aditya Sovereign Megacorp",
) -> dict[str, Any]:
    """Write compiled V10,000,000.0 Markdown & XML codex artifacts and verify integrity."""
    p_dir = Path(prompts_dir)
    r_dir = Path(root_dir)
    p_dir.mkdir(parents=True, exist_ok=True)
    r_dir.mkdir(parents=True, exist_ok=True)

    md_res = compile_infinity_prompt(fmt="markdown", founder_company=founder_company)
    xml_res = compile_infinity_prompt(fmt="xml", founder_company=founder_company)

    # Strictly verify XML parses without error before persisting
    ET.fromstring(xml_res["content"])

    md_path = p_dir / "OMNIVERSE_V10000000_INFINITY_CODEX_MASTER_PROMPT.md"
    xml_path = p_dir / "OMNIVERSE_V10000000_INFINITY_CODEX_MASTER_PROMPT.xml"
    root_md_path = r_dir / "THE_SUPREME_INFINITY_V10000000_MASTER_PROMPT.md"

    md_path.write_text(md_res["content"], encoding="utf-8")
    xml_path.write_text(xml_res["content"], encoding="utf-8")
    root_md_path.write_text(md_res["content"], encoding="utf-8")

    return {
        "version": VERSION_TAG,
        "founder_company": founder_company,
        "cosmos_count": md_res["cosmos_count"],
        "top1000_count": md_res["top1000_count"],
        "markdown_bytes": md_res["byte_count"],
        "markdown_lines": md_res["line_count"],
        "markdown_sha256": md_res["sha256"],
        "xml_bytes": xml_res["byte_count"],
        "xml_lines": xml_res["line_count"],
        "xml_sha256": xml_res["sha256"],
        "files": [
            str(md_path.resolve()),
            str(xml_path.resolve()),
            str(root_md_path.resolve()),
        ],
    }
