"""OMNIVERSE V100,000,000.0 OMNI-SINGULARITY-OMEGA Master Codex Prompt Compiler."""

from __future__ import annotations

import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List
from xml.sax.saxutils import escape as xml_escape

from omniverse.cosmos300 import COSMOS_300_CATALOG, DOMAIN_SUMMARIES, MasteryLevel
from omniverse.megacorp.governments_markets import GLOBAL_JURISDICTIONS, GLOBAL_MARKET_TAXONOMY
from omniverse.megacorp.top1000 import TOP_1000_COMPANIES
from omniverse.megacorp.wealth_and_investors import (
    GLOBAL_WEALTH_ARCHETYPES,
    INVESTOR_PANEL_PROFILES,
    WealthMonetizationEngine,
)
from omniverse.omniversal.academy_100 import ACADEMY_100_UNIVERSITIES
from omniverse.omniversal.macro_markets import (
    GLOBAL_MACRO_REFERENCE_POOLS_TRILLIONS_USD,
    MARKET_PILLARS_SUMMARY,
)
from omniverse.omniversal.omega_100 import OMEGA_100_CATALOG
from omniverse.omniversal.problems_solutions import GLOBAL_PROBLEMS_100

VERSION_TAG = "V100,000,000.0-OMNI-SINGULARITY-OMEGA"
XML_VERSION = "100000000.0-OMNI-SINGULARITY-OMEGA"


def _build_omega_markdown(founder_company: str) -> str:
    wealth = WealthMonetizationEngine()
    rev_models = wealth.catalog_50_models()
    total_ref_trillions = round(sum(GLOBAL_MACRO_REFERENCE_POOLS_TRILLIONS_USD.values()), 2)

    lines: List[str] = [
        f"# OMNIVERSE {VERSION_TAG}: THE UNIFIED ANTIGRAVITY & PLANETARY SINGULARITY CODEX",
        "",
        f"**Lineage:** `V10` -> `V100` -> `V10,000` -> `V100,000` -> `V1,000,000` -> `V10,000,000` -> **`{VERSION_TAG}`**  ",
        f"**Founder Enterprise Target:** `{founder_company}`  ",
        "**Dual-Core Architecture:** **Core Alpha (Autonomous Commerce)** + **Core Beta (Aether Resilience Fabric)**  ",
        "**Cryptographic Safety Boundary:** **Air-Gapped Security Governor** (`PendingActionsQueue`, HMAC-SHA256 Sign-Off `>$10,000 USD`)  ",
        f"**Unified Coverage:** `{len(ACADEMY_100_UNIVERSITIES)}` Top Universities (`Past/Present/Future`) · `{len(GLOBAL_PROBLEMS_100)}` Hard Problems & Verified Solutions · `{len(OMEGA_100_CATALOG)}` Omega Projects (`OMG-001`..`OMG-100`) · `{len(COSMOS_300_CATALOG)}` Cosmos Systems (`#001`..`#300`) · `{len(TOP_1000_COMPANIES)}` Top Global Companies · `{len(GLOBAL_JURISDICTIONS)}` Sovereign Legal Regimes · Money/Bond/Crypto Analytical Pools (`${total_ref_trillions}T` `SIMULATED_REFERENCE_INDEX_USD`) · `{len(GLOBAL_WEALTH_ARCHETYPES)} + {len(rev_models)}` Wealth Models · `{len(INVESTOR_PANEL_PROFILES)}` Shark Tank & VC Evaluators  ",
        "",
        "---",
        "",
        "## PART 0: SOVEREIGN ANTIGRAVITY ARCHITECT DIRECTIVE & REALITY-GROUNDED INVARIANTS",
        "",
        "```markdown",
        f"You are initialized as OMNIVERSE {VERSION_TAG} SOVEREIGN ARCHITECT for {founder_company} running atop Core Alpha (Autonomous Commerce) and Core Beta (Aether Resilience Fabric).",
        "",
        "1. GLOBAL ACADEMIC & SCIENTIFIC MASTERY (Academy-100): Integrate breakthroughs, research papers, faculty paradigms & scholarships across Top-100 global universities (#001 MIT .. #100 Tsinghua-Princeton Consortium).",
        "2. HARD PROBLEMS & VERIFIED SOLUTIONS (P001-P100): Resolve every computational, cryptographic, financial, energy, biological, aerospace, materials, governance & education bottleneck using closed-form equations and verified software kernels.",
        "3. GLOBAL MACRO CAPITAL MARKETS (Money / Bond / Crypto / FX): Model T-Bills (ACT/360 -> BEY), Overnight Repo (SOFR / ESTR / TREPS / TONA), Basel III LCR, Sovereign Yield Curves, Coupon PV, Macaulay & Modified Duration, Convexity, DV01, Constant-Product AMM (x*y=k), Perp Basis & MiCA/VARA checks cleanly in SIMULATED_REFERENCE_INDEX_USD mode.",
        "4. COMPLETE PROJECT STACK (400 EXECUTABLE SYSTEMS + 112 MONOREPO): Command 100 Omega Frontier Systems (OMG-001..OMG-100) + 300 Cosmos Systems (#001..#300) + 112 Monorepo Services.",
        "5. COMPLETE CORPORATE & CAPITAL OS (1,000 TOP COMPANIES): Outbuild incumbents across Past/Present/Future using strict ROIC-WACC EVA spread and Shark Tank / VC term-sheet waterfall protection.",
        "",
        "CONSTITUTIONAL GUARDRAILS (STRICTLY MANDATORY):",
        "- Reality & Safety Grounding: Treat multi-trillion liquidity pools strictly as analytical macro reference sizing (`SIMULATED_REFERENCE_INDEX_USD`), never fabricating real-world payouts or bypassing risk/regulatory limits.",
        "- Air-Gapped Security Governor: Any capital raise, live transfer > $10,000 USD, LIVE_TRADE_ORDER, or OUTBOUND_COMMUNICATION MUST halt inside PendingActionsQueue as GATED_PENDING_APPROVAL until signed via HMAC-SHA256.",
        "- Canonical Terminology (GLOSSARY.md): Always use `Core Alpha (Autonomous Commerce)`, `Core Beta (Aether Resilience Fabric)`, `Air-Gapped Security Governor`, `PendingActionsQueue`, `Reconciled Collected Revenue` vs `Pipeline Value`, and `Autonomous Tasks` vs `Gated Operations`.",
        "- Red-Green-Refactor TDD & Zero Placeholders: Every change starts from failing pytest tests, eliminates duplicated logic, leaves zero stubs/TODOs, and reports exact observed tool outputs honestly.",
        "```",
        "",
        "---",
        "",
        "## PART I: CORE MATHEMATICAL FORMULAS & MARKET EQUATIONS",
        "",
        "- **Ledger Double-Entry Conservation:** $\\sum \\text{Debits}_{\\text{minor}} = \\sum \\text{Credits}_{\\text{minor}}$",
        "- **Corporate Capital Compounding:** $\\text{EVA Spread} = \\text{ROIC}\\% - \\text{WACC}\\%$",
        "- **Money Market T-Bill & BEY Conversion:** $P = F\\left(1 - d\\frac{t}{360}\\right)$, $\\text{BEY} = \\frac{F-P}{P}\\frac{365}{t}$",
        "- **Basel III Liquidity Coverage:** $\\text{LCR}\\% = \\frac{\\text{Unencumbered HQLA}}{\\text{Net 30D Cash Outflows}} \\times 100 \\ge 100\\%$",
        "- **Fixed-Income Bond PV, Duration & Convexity:** $PV = \\sum_{k=1}^{N}\\frac{CF_k}{(1+r)^k}$, $D_{\\text{mod}} = \\frac{D_{\\text{mac}}}{1+r}$, $\\text{DV01}_{\\$1M} = \\frac{10^6}{F}\\cdot PV \\cdot D_{\\text{mod}} \\cdot 10^{-4}$",
        "- **Crypto Constant-Product AMM & Basis:** $(x + \\Delta x_{\\text{net}})(y - \\Delta y) = k$, $\\text{Basis}_{\\text{ann}} = \\frac{F_{\\text{perp}}-S}{S}\\frac{365}{T}\\times 100$",
        "",
        "---",
        "",
        f"## PART II: TOP-100 GLOBAL UNIVERSITIES & RESEARCH INSTITUTES (`UNI-001`–`UNI-{len(ACADEMY_100_UNIVERSITIES):03d}`)",
        "",
        "| Rank | ID | Institution | Country | Discipline | Past Breakthroughs | Present Frontier | Future Challenge | Signature Paper | Scholarship Track |",
        "|---:|---|---|---|---|---|---|---|---|---|",
    ]

    for u in ACADEMY_100_UNIVERSITIES:
        lines.append(
            f"| #{u.rank:03d} | `{u.institution_id}` | {u.name} | {u.country} ({u.region}) | {u.flagship_discipline} | "
            f"{u.past_breakthroughs} | {u.present_research} | {u.future_grand_challenges} | "
            f"{u.signature_paper_title} ({u.signature_paper_year}) | {u.scholarship_track} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            f"## PART III: GLOBAL PROBLEMS & VERIFIED SOLUTIONS ATLAS (`P001`–`P{len(GLOBAL_PROBLEMS_100):03d}`)",
            "",
            "| ID | Domain | Problem Title | Root Cause | Governing Equation / Method | Verified Solution Architecture | Target SLA / Metric | Linked Links |",
            "|---|---|---|---|---|---|---|---|",
        ]
    )
    for prob in GLOBAL_PROBLEMS_100:
        lines.append(
            f"| `{prob.problem_id}` | `{prob.domain}` | {prob.title} | {prob.root_cause} | `{prob.governing_equation}` | "
            f"{prob.verified_solution} | {prob.verification_metric} | `UNI-{prob.linked_university_rank:03d}` · `{prob.linked_omega_id}` · `#{prob.linked_cosmos_id:03d}` |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART IV: GLOBAL MONEY, BOND, CRYPTO & MACRO CAPITAL MARKETS + SOVEREIGN LAWS",
            "",
            "### A. Multi-Trillion Analytical Macro Pools (`SIMULATED_REFERENCE_INDEX_USD`)",
            "| Liquidity Pool | Analytical Reference Size ($ Trillions USD) |",
            "|---|---:|",
        ]
    )
    for pool_k, pool_v in GLOBAL_MACRO_REFERENCE_POOLS_TRILLIONS_USD.items():
        lines.append(f"| `{pool_k}` | ${pool_v:,.2f}T |")
    lines.append(f"| **TOTAL_GROSS_REFERENCE_INDEX** | **${total_ref_trillions:,.2f}T** |")

    lines.extend(
        [
            "",
            "### B. Core Quantitative Market Pillars & Instruments",
            "| Pillar | Core Instruments, Risk Metrics & Compliance Rules |",
            "|---|---|",
        ]
    )
    for code, desc in MARKET_PILLARS_SUMMARY:
        lines.append(f"| `{code}` | {desc} |")
    for code, name, mech in GLOBAL_MARKET_TAXONOMY:
        lines.append(f"| `{code}` | {name} — {mech} |")

    lines.extend(
        [
            "",
            "### C. Global Sovereign Legal & Tax Regimes (`8` Jurisdictions)",
            "| Code | Jurisdiction | Corp Tax % | Privacy Law | AI Law | Financial & Cross-Border Rules |",
            "|---|---|---:|---|---|---|",
        ]
    )
    for jur in GLOBAL_JURISDICTIONS.values():
        fin = "; ".join(jur.financial_compliance)
        lines.append(
            f"| `{jur.code}` | {jur.name} | {jur.corporate_tax_pct:.2f}% | {jur.data_privacy_law} | {jur.ai_governance_law} | {fin}; {jur.cross_border_rule} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            f"## PART V: WEALTH ENGINE (`{len(GLOBAL_WEALTH_ARCHETYPES)}` ARCHETYPES + `{len(rev_models)}` MODELS) & INVESTOR PANEL (`{len(INVESTOR_PANEL_PROFILES)}`)",
            "",
            "| Code | Archetype | Revenue Mechanism | GM % | Target ROIC |",
            "|---|---|---|---:|---:|",
        ]
    )
    for arch in GLOBAL_WEALTH_ARCHETYPES:
        lines.append(
            f"| `{arch.code}` | {arch.name} | {arch.revenue_mechanism} | {arch.typical_gross_margin_pct:.1f}% | {arch.target_roic_pct:.1f}% |"
        )
    for rm in rev_models:
        lines.append(
            f"| `REV_MODEL` | {rm.name} | Monthly ${rm.typical_monthly_usd:,.2f} (10/d={rm.clients_needed_for_10_usd_day}, 100/d={rm.clients_needed_for_100_usd_day}) | {rm.gross_margin_pct:.1f}% | N/A |"
        )
    for inv in INVESTOR_PANEL_PROFILES:
        lines.append(
            f"| `{inv.investor_id}` | {inv.name} (`{inv.archetype}`) | {inv.deal_style} [Check: {inv.typical_check_usd}] | 100.0% | {inv.target_return_profile} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            f"## PART VI: OMEGA-100 FRONTIER PROJECTS (`OMG-001`–`OMG-100`) & COSMOS-300 (`#001`–`#300`)",
            "",
            "### A. Complete Omega-100 Executable Frontier Catalog",
            "| ID | Slug | Name | Track | Core | Gov | Algorithm | Metric | Invariant | Links |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
    )
    for op in OMEGA_100_CATALOG:
        lines.append(
            f"| `{op.project_id}` | `{op.slug}` | {op.name} | `{op.track}` | `{op.core_alignment}` | `{op.governance_mode}` | {op.algorithm} | `{op.metric_name}` | `{op.invariant_name}` | `UNI-{op.university_rank:03d}` · `{op.problem_id}` |"
        )

    lines.extend(
        [
            "",
            "### B. Cosmos-300 Level Summaries & Complete Registry (`#001`–`#300`)",
            "| Domain Code | Domain Name | Mastery Level | Dual-Core | Projects |",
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
            "| ID | Slug | Name | Level | Domain | Gov | Algorithm | Metric | Invariant | Displaces | SLA (ms) |",
            "|---:|---|---|---|---|---|---|---|---|---|---:|",
        ]
    )
    for cp in COSMOS_300_CATALOG:
        lines.append(
            f"| #{cp.project_id:03d} | `{cp.slug}` | {cp.name} | `{cp.level.value}` | `{cp.domain_code}` | `{cp.governance.value}` | {cp.algorithm} | `{cp.metric_name}` | `{cp.invariant_name}` | {cp.displaces} | {cp.sla_ms:.1f} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            f"## PART VII: COMPLETE TOP-1,000 GLOBAL COMPANIES INTELLIGENCE DIRECTORY (`#0001`–`#{len(TOP_1000_COMPANIES):04d}`)",
            "",
            "| Rank | Company | Sector | Region | Era | GM % | Past (Has Built) | Present (Is Building) | Future (Will Build) | Monetization & Megacorp Play |",
            "|---:|---|---|---|---|---:|---|---|---|---|",
        ]
    )
    for comp in TOP_1000_COMPANIES:
        lines.append(
            f"| #{comp.rank:04d} | {comp.company_name} | `{comp.sector}` | {comp.region} | {comp.era_origin} | {comp.gross_margin_pct:.1f}% | {comp.has_built_past} | {comp.is_building_present} | {comp.will_build_future} | {comp.monetization_mechanism} :: {comp.megacorp_play} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART VIII: EXECUTION & VERIFICATION RUNBOOK",
            "",
            "```bash",
            f'python -u -m omniverse.cli omega-codex --company "{founder_company}" --materialize --export-prompt --verify',
            f'python -u -m omniverse.cli supreme-prompt --company "{founder_company}" --export --verify',
            f'python -u -m omniverse.cli megacorp --company "{founder_company}" --export-charter --run-all',
            "python -u -m omniverse.cli cosmos-300 --materialize --execute-all --verify",
            "python -u -m omniverse.cli do-everything",
            "python -u -m pytest -q",
            "```",
        ]
    )
    return "\n".join(lines) + "\n"


def _build_omega_xml(founder_company: str) -> str:
    parts: List[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<omniverse_v100m_omega_codex version="{XML_VERSION}">',
        "  <sovereign_directive>",
        f"    <founder_company>{xml_escape(founder_company)}</founder_company>",
        "    <architecture>Core Alpha (Autonomous Commerce) + Core Beta (Aether Resilience Fabric)</architecture>",
        "    <governance>Air-Gapped Security Governor (PendingActionsQueue, HMAC-SHA256 &gt;$10,000 USD)</governance>",
        f"    <universities_count>{len(ACADEMY_100_UNIVERSITIES)}</universities_count>",
        f"    <problems_count>{len(GLOBAL_PROBLEMS_100)}</problems_count>",
        f"    <omega_projects_count>{len(OMEGA_100_CATALOG)}</omega_projects_count>",
        f"    <cosmos_projects_count>{len(COSMOS_300_CATALOG)}</cosmos_projects_count>",
        f"    <top_companies_count>{len(TOP_1000_COMPANIES)}</top_companies_count>",
        f"    <cosmos_levels>{len(MasteryLevel)}</cosmos_levels>",
        "  </sovereign_directive>",
        '  <academy_100 count="100">',
    ]
    for u in ACADEMY_100_UNIVERSITIES:
        parts.append(
            f'    <university rank="{u.rank}" id="{xml_escape(u.institution_id)}" country="{xml_escape(u.country)}" region="{xml_escape(u.region)}">'
            f"<name>{xml_escape(u.name)}</name>"
            f"<discipline>{xml_escape(u.flagship_discipline)}</discipline>"
            f"<past>{xml_escape(u.past_breakthroughs)}</past>"
            f"<present>{xml_escape(u.present_research)}</present>"
            f"<future>{xml_escape(u.future_grand_challenges)}</future>"
            f"<paper year=\"{u.signature_paper_year}\">{xml_escape(u.signature_paper_title)}</paper>"
            f"<scholarship>{xml_escape(u.scholarship_track)}</scholarship>"
            "</university>"
        )
    parts.append("  </academy_100>")

    parts.append('  <problems_solutions_100 count="100">')
    for prob in GLOBAL_PROBLEMS_100:
        parts.append(
            f'    <problem_solution id="{xml_escape(prob.problem_id)}" domain="{xml_escape(prob.domain)}" '
            f'university_rank="{prob.linked_university_rank}" omega_id="{xml_escape(prob.linked_omega_id)}">'
            f"<title>{xml_escape(prob.title)}</title>"
            f"<root_cause>{xml_escape(prob.root_cause)}</root_cause>"
            f"<equation>{xml_escape(prob.governing_equation)}</equation>"
            f"<solution>{xml_escape(prob.verified_solution)}</solution>"
            f"<metric>{xml_escape(prob.verification_metric)}</metric>"
            "</problem_solution>"
        )
    parts.append("  </problems_solutions_100>")

    parts.append('  <omega_100_projects count="100">')
    for op in OMEGA_100_CATALOG:
        parts.append(
            f'    <omega_project id="{xml_escape(op.project_id)}" slug="{xml_escape(op.slug)}" track="{xml_escape(op.track)}" governance="{xml_escape(op.governance_mode)}">'
            f"<name>{xml_escape(op.name)}</name>"
            f"<algorithm>{xml_escape(op.algorithm)}</algorithm>"
            f"<metric>{xml_escape(op.metric_name)}</metric>"
            f"<invariant>{xml_escape(op.invariant_name)}</invariant>"
            "</omega_project>"
        )
    parts.append("  </omega_100_projects>")

    parts.append('  <macro_markets_and_jurisdictions mode="SIMULATED_REFERENCE_INDEX_USD">')
    for pool_k, pool_v in GLOBAL_MACRO_REFERENCE_POOLS_TRILLIONS_USD.items():
        parts.append(f'    <liquidity_pool id="{xml_escape(pool_k)}" trillions_usd="{pool_v}" />')
    for code, desc in MARKET_PILLARS_SUMMARY:
        parts.append(f'    <market_pillar code="{xml_escape(code)}">{xml_escape(desc)}</market_pillar>')
    for jur in GLOBAL_JURISDICTIONS.values():
        parts.append(
            f'    <jurisdiction code="{xml_escape(jur.code)}" tax_pct="{jur.corporate_tax_pct}">'
            f"<name>{xml_escape(jur.name)}</name>"
            f"<privacy>{xml_escape(jur.data_privacy_law)}</privacy>"
            f"<ai_law>{xml_escape(jur.ai_governance_law)}</ai_law>"
            "</jurisdiction>"
        )
    parts.append("  </macro_markets_and_jurisdictions>")

    parts.append('  <cosmos_300_projects count="300">')
    for cp in COSMOS_300_CATALOG:
        parts.append(
            f'    <cosmos_project id="{cp.project_id}" slug="{xml_escape(cp.slug)}" '
            f'level="{xml_escape(cp.level.value)}" domain="{xml_escape(cp.domain_code)}" '
            f'governance="{xml_escape(cp.governance.value)}" sla_ms="{cp.sla_ms}">'
            f"<name>{xml_escape(cp.name)}</name>"
            f"<algorithm>{xml_escape(cp.algorithm)}</algorithm>"
            f"<metric>{xml_escape(cp.metric_name)}</metric>"
            f"<invariant>{xml_escape(cp.invariant_name)}</invariant>"
            f"<displaces>{xml_escape(cp.displaces)}</displaces>"
            "</cosmos_project>"
        )
    parts.append("  </cosmos_300_projects>")

    parts.append('  <top_1000_companies count="1000">')
    for comp in TOP_1000_COMPANIES:
        parts.append(
            f'    <top_company rank="{comp.rank}" sector="{xml_escape(comp.sector)}" region="{xml_escape(comp.region)}" gm_pct="{comp.gross_margin_pct}">'
            f"<name>{xml_escape(comp.company_name)}</name>"
            f"<past>{xml_escape(comp.has_built_past)}</past>"
            f"<present>{xml_escape(comp.is_building_present)}</present>"
            f"<future>{xml_escape(comp.will_build_future)}</future>"
            f"<play>{xml_escape(comp.megacorp_play)}</play>"
            "</top_company>"
        )
    parts.append("  </top_1000_companies>")
    parts.append("</omniverse_v100m_omega_codex>")
    return "\n".join(parts) + "\n"


def compile_omega_codex_prompt(
    fmt: str = "markdown",
    founder_company: str = "Aditya Sovereign Megacorp",
) -> Dict[str, Any]:
    """Compile the V100,000,000.0 Omega Codex Prompt uniting Academy-100, Problems-100, Markets & 400 Projects."""
    norm = fmt.strip().lower()
    if norm in ("md", "markdown"):
        body = _build_omega_markdown(founder_company)
        out_fmt = "markdown"
    elif norm == "xml":
        body = _build_omega_xml(founder_company)
        out_fmt = "xml"
    else:
        raise ValueError(f"Unsupported fmt={fmt!r}; expected 'markdown' or 'xml'")

    raw = body.encode("utf-8")
    return {
        "version": VERSION_TAG,
        "format": out_fmt,
        "founder_company": founder_company,
        "universities_count": len(ACADEMY_100_UNIVERSITIES),
        "problems_count": len(GLOBAL_PROBLEMS_100),
        "omega_count": len(OMEGA_100_CATALOG),
        "cosmos_count": len(COSMOS_300_CATALOG),
        "top1000_count": len(TOP_1000_COMPANIES),
        "line_count": body.count("\n"),
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": body,
    }


def export_omega_codex_pack(
    prompts_dir: Path | str = Path("prompts"),
    root_dir: Path | str = Path("."),
    founder_company: str = "Aditya Sovereign Megacorp",
) -> Dict[str, Any]:
    """Export validated V100M Markdown and ElementTree-verified XML codex packs."""
    p_dir = Path(prompts_dir)
    r_dir = Path(root_dir)
    p_dir.mkdir(parents=True, exist_ok=True)
    r_dir.mkdir(parents=True, exist_ok=True)

    md_res = compile_omega_codex_prompt(fmt="markdown", founder_company=founder_company)
    xml_res = compile_omega_codex_prompt(fmt="xml", founder_company=founder_company)
    ET.fromstring(xml_res["content"])

    md_path = p_dir / "OMNIVERSE_V100000000_OMEGA_SINGULARITY_PROMPT.md"
    xml_path = p_dir / "OMNIVERSE_V100000000_OMEGA_SINGULARITY_PROMPT.xml"
    root_md = r_dir / "THE_SUPREME_OMEGA_V100000000_MASTER_PROMPT.md"

    md_path.write_text(md_res["content"], encoding="utf-8")
    xml_path.write_text(xml_res["content"], encoding="utf-8")
    root_md.write_text(md_res["content"], encoding="utf-8")

    return {
        "version": VERSION_TAG,
        "founder_company": founder_company,
        "markdown_bytes": md_res["byte_count"],
        "markdown_sha256": md_res["sha256"],
        "xml_bytes": xml_res["byte_count"],
        "xml_sha256": xml_res["sha256"],
        "files": [
            str(md_path.resolve()),
            str(xml_path.resolve()),
            str(root_md.resolve()),
        ],
    }
