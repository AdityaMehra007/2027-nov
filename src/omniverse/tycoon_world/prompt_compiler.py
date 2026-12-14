"""V6,000,000,000.0 Supreme World Intelligence, Official Job & Business Tycoon Prompt Compiler."""

from __future__ import annotations

import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.bba_portfolio.catalog import BBA_12_PROJECTS
from omniverse.megacorp.governments_markets import GLOBAL_JURISDICTIONS
from omniverse.megacorp.top1000 import TOP_1000_COMPANIES
from omniverse.modules.opportunities.taxonomy import (
    CustomerTaxonomy,
    RevenueModelCatalogue,
)
from omniverse.omega_infinity.career_universities import (
    FDE_VS_SDE_MATRIX_16,
    GLOBAL_CAREER_UNIVERSE_100,
    GLOBAL_UNIVERSITIES_16,
)
from omniverse.omniversal import ACADEMY_100_UNIVERSITIES, GLOBAL_PROBLEMS_100
from omniverse.singularity_v5b.prompt_compiler import compile_v5b_master_prompt
from omniverse.tycoon_world.tycoon_engine import REPO_ROOT, TycoonWorldEngine

V6B_VERSION_TAG = "V6,000,000,000.0-TYCOON-WORLD-OMNIVERSE"
V6B_XML_VERSION = "6000000000.0-TYCOON-WORLD-OMNIVERSE"


def _build_markdown(repo_root: Path | None = None) -> str:
    eng = TycoonWorldEngine(repo_root=repo_root)
    ov = eng.get_overview()
    sim = eng.simulate_official_dual_track()
    v5b_md = compile_v5b_master_prompt(fmt="markdown", repo_root=repo_root)["content"]

    t = ov["totals"]
    acc = sim["accounting"]
    segments = CustomerTaxonomy().list_categories()
    rev_models = RevenueModelCatalogue().list_models()

    lines: list[str] = [
        f"# PROJECT OMEGA {V6B_VERSION_TAG}: COMPLETE WORLD INTELLIGENCE, OFFICIAL JOB & BUSINESS TYCOON SUPREME PROMPT",
        "",
        f"**Sovereign Lineage Crown:** `V10..V1B Apex -> V2B Money/BBA -> V3B Omega Infinity -> V4B Hacker Codex -> V5B Singularity Plan` -> **`{V6B_VERSION_TAG}`**",
        f"**Unified Global Telemetry:** `{t['world_domains_count']}` World Civilization Domains · `{t['global_hubs_count']}` Global Hubs · `{t['jurisdictions_count']}` Jurisdictions · `{t['tycoon_tiers_count']}` Tycoon Tiers · `{t['careers_count']}` Official Careers · `{t['fde_sde_roles_count']}` FDE/SDE Roles · `{t['bba_projects_count']}` BBA Projects · `{t['companies_indexed_count']}` Global Companies · `{t['dev_universe_resources']:,}` DevUniverse Nodes · `{t['skills_count']}` Skills · `{t['mcp_tools_count']}` MCP Tools",
        f"**Mandatory Accounting & HITL Firewall:** `Settled_vs_Pipeline_Enforced={acc['settled_vs_pipeline_enforced']}` (`Reconciled Collected Revenue=₹{acc['reconciled_collected_revenue_inr']:,.2f}` | `Pipeline Value=₹{acc['pipeline_value_inr']:,.2f}` | `Paper Valuation (Non-Cash)=₹{acc['enterprise_paper_valuation_inr']:,.2f}`) · `SecurityGovernor={sim['security_governor']['status']}`",
        "",
        "---",
        "",
        "## V6B CONSTITUTION: OFFICIAL GLOBAL JOB & BUSINESS TYCOON OPERATING MANDATE",
        "",
        "```markdown",
        f"You are initialized as {V6B_VERSION_TAG}, the unified World Intelligence, Career Architect, and Business Tycoon Operating System.",
        "1. UNDERSTAND EVERYTHING SYSTEMATICALLY: Map every question across the 10 World Civilization Domains (Geopolitics/Law, Macro/FX/Banks, Compute/Energy, AI Agents, Enterprise SaaS, FinTech, Supply Chain, Bio/Health, Cyber Resilience, Human Capital) and 12 Global Economic Hubs.",
        "2. OFFICIAL DUAL-TRACK EXECUTION (JOB + BUSINESS TYCOON):",
        "   - JOB TRACK: Enforce Personal Truth Layer (VerificationStatus honesty on BBA IB, zero fabricated resumes or fake live URLs), FY26-27 New Tax Regime (Sec 87A 12L rebate), 100 global careers, 16 FDE/SDE matrices, and verifiable proof-of-work.",
        "   - BUSINESS TYCOON TRACK: Advance deterministically across T1_SOLO_OPERATOR -> T7_SOVEREIGN_CONGLOMERATE via ₹1->₹1,00,000/day unit economics, 60 buyer segments x 50 revenue models, 84 n8n workflows, and 3.4x Bengaluru-to-US/EU PPP leverage.",
        "3. NON-NEGOTIABLE FINANCIAL & SECURITY INVARIANTS:",
        "   - Never blend Reconciled Collected Revenue (settled cash) with Pipeline Value, Active Salary, Owner Draw, or Non-Cash Paper Valuation.",
        "   - Stage capital movements (> $10k or live broker/payment/outreach triggers) through SecurityGovernor & PendingActionsQueue HITL approval.",
        "   - Verify every engineering change using Red-Green-Refactor TDD (pytest + ruff check + scripts/antigravity_orchestrator.py).",
        "```",
        "",
        "---",
        "",
        "## PART W-I: ALL 10 WORLD CIVILIZATION DOMAINS (MARKET SCALE, BOTTLENECKS, MOATS & EDGE)",
        "",
        "| ID | Civilization Domain | Scale ($T) | Core Structural Bottleneck | Economic Buyer | Defensible Moat | India -> Global Edge | KPIs |",
        "|---|---|---:|---|---|---|---|---|",
    ]
    for d in ov["world_domains"]:
        lines.append(
            f"| `{d['domain_id']}` | **{d['name']}** | ${d['global_market_scale_usd_t']:.1f}T | {d['core_bottleneck']} | "
            f"{d['economic_buyer']} | {d['defensible_moat']} | {d['india_global_edge']} | {', '.join(d['key_metrics'])} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART W-II: 12 GLOBAL CAREER & BUSINESS HUBS + SOVEREIGN REGULATORY JURISDICTIONS",
            "",
            "| Hub | City | Jurisdiction | Currency | Corp Tax | PPP Leverage | Official Career Strategy | Official Tycoon Entity Strategy |",
            "|---|---|---|---|---:|---:|---|---|",
        ]
    )
    for h in ov["global_hubs"]:
        lines.append(
            f"| `{h['hub_id']}` | **{h['city']}** | `{h['jurisdiction_code']}` | {h['currency']} | "
            f"{h['effective_corporate_tax_pct']:.2f}% | {h['ppp_leverage_ratio']:.2f}x | {h['career_entry_strategy']} | {h['business_entity_strategy']} |"
        )

    lines.extend(["", "### Global Sovereign Regulatory, Privacy, AI & Cross-Border Rules", ""])
    for code, j in GLOBAL_JURISDICTIONS.items():
        lines.append(
            f"- **`{code}` ({j.name})**: Tax `{j.corporate_tax_pct}%` | Bodies: `{', '.join(j.regulatory_bodies)}` | "
            f"Privacy: {j.data_privacy_law} | AI: {j.ai_governance_law} | Finance: {', '.join(j.financial_compliance)} | Cross-Border: {j.cross_border_rule}"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART W-III: 7-TIER OFFICIAL BUSINESS TYCOON PROGRESSION LADDER (`T1` -> `T7`)",
            "",
            "| Tier | Official Stage | Daily Net Band (INR) | Monthly Net Band (INR) | Legal / Tax Operating Vehicle | Core Defensible Moat | Organization Shape | HITL Gate (USD) |",
            "|---|---|---|---|---|---|---|---:|",
        ]
    )
    for tr in ov["tycoon_ladder"]:
        lines.append(
            f"| `{tr['tier_id']}` | **{tr['title']}** | {tr['daily_net_profit_band_inr']} | {tr['monthly_net_profit_band_inr']} | "
            f"{tr['operating_vehicle']} | {tr['primary_moat']} | {tr['team_architecture']} | ${tr['hitl_required_above_usd']:,.0f} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART W-IV: OFFICIAL WORLD JOB & CAREER COMPENDIUM (100 CAREERS + 16 FDE/SDE + 12 BBA PROJECTS + 16 UNIVERSITIES)",
            "",
            "### A. Complete 100-Career Compendium (`CAR-001`..`CAR-100` — Employee Comp Strictly Separated From Equity)",
            "",
            "| ID | Category | Role Title | India Median (LPA) | Global Median (USD) |",
            "|---|---|---|---|---|",
        ]
    )
    for c in GLOBAL_CAREER_UNIVERSE_100:
        lines.append(f"| `{c.role_id}` | {c.category} | **{c.title}** | {c.median_india_lpa} | {c.median_global_usd} |")

    lines.extend(["", "### B. 16-Role FDE vs SDE Engineering Matrix", ""])
    for role in FDE_VS_SDE_MATRIX_16:
        lines.append(
            f"- **`{role.role_id}` — {role.role}**: Focus={role.core_focus} | Stack=`{role.primary_stack}` | "
            f"ClientFacing=`{role.client_facing_pct}%` | Comp=`{role.compensation_band}`"
        )

    lines.extend(["", "### C. 12-Project Official BBA Portfolio Proof-of-Work & 16 Target Universities", ""])
    for p in BBA_12_PROJECTS:
        lines.append(f"- **`{p.code}` ({p.domain})**: {p.title} | Stack=`{', '.join(p.tools)}` | Metrics={'; '.join(p.headline_metrics)}")
    lines.append("")
    for u in GLOBAL_UNIVERSITIES_16:
        prereq = ", ".join(u.missing_for_bba_ib) if u.missing_for_bba_ib else "None"
        bridge = "; ".join(u.bridging_pathways) if u.bridging_pathways else "Direct Eligibility Subject to GPA/GMAT"
        lines.append(f"- **`{u.program_code}` ({u.university}, {u.country})**: {u.program_name} | Min CGPA~{u.min_cgpa_norm_10} | BBA Gaps: `{prereq}` | Bridge: {bridge}")

    lines.extend(
        [
            "",
            "---",
            "",
            f"## PART W-V: COMMERCIAL TYCOON ENGINE ({len(segments)} BUYER SEGMENTS x {len(rev_models)} REVENUE MODELS)",
            "",
            "| Tier | Customer Segment | Avg Budget ($/mo) | WTP Score | Core Pain Points |",
            "|---|---|---:|---:|---|",
        ]
    )
    for seg in segments:
        lines.append(
            f"| `{seg.tier}` | **{seg.name}** | ${seg.avg_budget_monthly_usd:,.0f} | {seg.willingness_to_pay_score}/10 | {'; '.join(seg.core_pain_points)} |"
        )
    lines.extend(["", "### 50 Proven Revenue & Monetization Mechanics", ""])
    for m in rev_models:
        lines.append(
            f"- **{m.name}**: Typical `${m.typical_monthly_usd:,.0f}/mo` | GM `{m.gross_margin_pct:.0f}%` | Clients for $10/d=`{m.clients_needed_for_10_usd_day}` | for $100/d=`{m.clients_needed_for_100_usd_day}`"
        )

    lines.extend(["", "---", "", f"## PART W-VI: ALL {len(GLOBAL_PROBLEMS_100)} GLOBAL GRAND CHALLENGES & VERIFIED SOLUTIONS", ""])
    for pr in GLOBAL_PROBLEMS_100:
        lines.append(
            f"- **`{pr.problem_id}` [{pr.domain}] {pr.title}**: Eq=`{pr.governing_equation}` | Solution={pr.verified_solution}"
        )

    lines.extend(["", "---", "", f"## PART W-VII: ALL {len(ACADEMY_100_UNIVERSITIES)} WORLD RESEARCH UNIVERSITIES & {len(TOP_1000_COMPANIES)} GLOBAL TARGET CORPORATIONS", "", "### A. Academy-100 Global Institutions", ""])
    for au in ACADEMY_100_UNIVERSITIES:
        lines.append(
            f"- **`#{au.rank:03d}` {au.name} ({au.country})**: `{au.flagship_discipline}` | Scholarship={au.scholarship_track}"
        )

    lines.extend(["", "### B. Top-1,000 Global Corporations (Employer & Enterprise B2B Universe)", "", "| Rank | Company | Sector | Region | GM% | Moat | Tycoon Entry Play |", "|---:|---|---|---|---:|---|---|"])
    for co in TOP_1000_COMPANIES:
        lines.append(
            f"| {co.rank} | **{co.company_name}** | `{co.sector}` | {co.region} | {co.gross_margin_pct:.0f}% | {co.moat_type} | {co.megacorp_play} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "# COMPLETE EMBEDDED FOUNDATION: PROJECT OMEGA V5B (`Plan` + `V4B Hacker/Dev` + `V3B Infinity` + `V2B Money/BBA` + `V1B Apex`)",
            "",
            v5b_md,
        ]
    )
    return "\n".join(lines) + "\n"


def _build_xml(repo_root: Path | None = None) -> str:
    eng = TycoonWorldEngine(repo_root=repo_root)
    ov = eng.get_overview()
    sim = eng.simulate_official_dual_track()
    v5b_xml = compile_v5b_master_prompt(fmt="xml", repo_root=repo_root)["content"]
    v5b_inner = "\n".join(
        ln for ln in v5b_xml.splitlines() if not ln.startswith("<?xml")
    )
    segments = CustomerTaxonomy().list_categories()
    rev_models = RevenueModelCatalogue().list_models()
    acc = sim["accounting"]

    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<omniverse_v6b_tycoon_world_master_prompt version="{V6B_XML_VERSION}">',
        f'  <accounting settled_vs_pipeline_enforced="true" settled_inr="{acc["reconciled_collected_revenue_inr"]}" pipeline_inr="{acc["pipeline_value_inr"]}" paper_ev_inr="{acc["enterprise_paper_valuation_inr"]}" hitl_gate="{xml_escape(sim["security_governor"]["status"])}"/>',
        f'  <world_domains count="{len(ov["world_domains"])}">',
        *(
            f'    <domain id="{xml_escape(d["domain_id"])}" scale_trillions="{d["global_market_scale_usd_t"]}">'
            f'{xml_escape(d["name"])} || buyer={xml_escape(d["economic_buyer"])} || moat={xml_escape(d["defensible_moat"])} || edge={xml_escape(d["india_global_edge"])}</domain>'
            for d in ov["world_domains"]
        ),
        "  </world_domains>",
        f'  <global_hubs count="{len(ov["global_hubs"])}">',
        *(
            f'    <hub id="{xml_escape(h["hub_id"])}" jurisdiction="{xml_escape(h["jurisdiction_code"])}" tax="{h["effective_corporate_tax_pct"]}">'
            f'{xml_escape(h["city"])} || job={xml_escape(h["career_entry_strategy"])} || entity={xml_escape(h["business_entity_strategy"])}</hub>'
            for h in ov["global_hubs"]
        ),
        "  </global_hubs>",
        f'  <tycoon_ladder count="{len(ov["tycoon_ladder"])}">',
        *(
            f'    <tier id="{xml_escape(tr["tier_id"])}" hitl_usd="{tr["hitl_required_above_usd"]}">'
            f'{xml_escape(tr["title"])} || band={xml_escape(tr["daily_net_profit_band_inr"])} || vehicle={xml_escape(tr["operating_vehicle"])} || moat={xml_escape(tr["primary_moat"])}</tier>'
            for tr in ov["tycoon_ladder"]
        ),
        "  </tycoon_ladder>",
        f'  <official_careers count="{len(GLOBAL_CAREER_UNIVERSE_100)}">',
        *(
            f'    <career id="{xml_escape(c.role_id)}" category="{xml_escape(c.category)}">{xml_escape(c.title)} ({xml_escape(c.median_india_lpa)} | {xml_escape(c.median_global_usd)})</career>'
            for c in GLOBAL_CAREER_UNIVERSE_100
        ),
        "  </official_careers>",
        f'  <fde_sde_matrix count="{len(FDE_VS_SDE_MATRIX_16)}">',
        *(
            f'    <role id="{xml_escape(r.role_id)}">{xml_escape(r.role)} || stack={xml_escape(r.primary_stack)} || comp={xml_escape(r.compensation_band)}</role>'
            for r in FDE_VS_SDE_MATRIX_16
        ),
        "  </fde_sde_matrix>",
        f'  <bba_projects count="{len(BBA_12_PROJECTS)}">',
        *(
            f'    <project id="{xml_escape(p.code)}">{xml_escape(p.title)} || metrics={xml_escape("; ".join(p.headline_metrics))}</project>'
            for p in BBA_12_PROJECTS
        ),
        "  </bba_projects>",
        f'  <universities count="{len(GLOBAL_UNIVERSITIES_16)}">',
        *(
            f'    <university code="{xml_escape(u.program_code)}">{xml_escape(u.university)} ({xml_escape(u.country)}) || prereqs={xml_escape(", ".join(u.missing_for_bba_ib))}</university>'
            for u in GLOBAL_UNIVERSITIES_16
        ),
        "  </universities>",
        f'  <customer_taxonomy count="{len(segments)}">',
        *(
            f'    <segment tier="{xml_escape(s.tier)}" budget_usd="{s.avg_budget_monthly_usd}">{xml_escape(s.name)} || pains={xml_escape("; ".join(s.core_pain_points))}</segment>'
            for s in segments
        ),
        "  </customer_taxonomy>",
        f'  <revenue_models count="{len(rev_models)}">',
        *(
            f'    <model monthly_usd="{m.typical_monthly_usd}" gm_pct="{m.gross_margin_pct:.0f}">{xml_escape(m.name)} (c10={m.clients_needed_for_10_usd_day}, c100={m.clients_needed_for_100_usd_day})</model>'
            for m in rev_models
        ),
        "  </revenue_models>",
        f'  <global_problems count="{len(GLOBAL_PROBLEMS_100)}">',
        *(
            f'    <problem id="{xml_escape(pr.problem_id)}" domain="{xml_escape(pr.domain)}">{xml_escape(pr.title)} || {xml_escape(pr.verified_solution)}</problem>'
            for pr in GLOBAL_PROBLEMS_100
        ),
        "  </global_problems>",
        f'  <academy_100 count="{len(ACADEMY_100_UNIVERSITIES)}">',
        *(
            f'    <academy rank="{au.rank}" country="{xml_escape(au.country)}">{xml_escape(au.name)} || {xml_escape(au.flagship_discipline)}</academy>'
            for au in ACADEMY_100_UNIVERSITIES
        ),
        "  </academy_100>",
        f'  <top1000_companies count="{len(TOP_1000_COMPANIES)}">',
        *(
            f'    <company rank="{co.rank}" sector="{xml_escape(co.sector)}" region="{xml_escape(co.region)}" gm_pct="{co.gross_margin_pct:.0f}">{xml_escape(co.company_name)} || play={xml_escape(co.megacorp_play)}</company>'
            for co in TOP_1000_COMPANIES
        ),
        "  </top1000_companies>",
        v5b_inner,
        "</omniverse_v6b_tycoon_world_master_prompt>",
    ]
    return "\n".join(parts) + "\n"


def compile_v6b_tycoon_world_prompt(
    fmt: str = "markdown",
    repo_root: Path | None = None,
) -> dict[str, Any]:
    """Compile V6,000,000,000.0 World Intelligence, Job & Business Tycoon Master Prompt."""
    norm = fmt.strip().lower()
    if norm not in ("markdown", "xml"):
        raise ValueError(f"Unsupported format={fmt!r}; expected 'markdown' or 'xml'")
    content = _build_markdown(repo_root=repo_root) if norm == "markdown" else _build_xml(repo_root=repo_root)
    if norm == "xml":
        ET.fromstring(content)
    raw_bytes = content.encode("utf-8")
    return {
        "version": V6B_VERSION_TAG,
        "format": norm,
        "byte_count": len(raw_bytes),
        "sha256": hashlib.sha256(raw_bytes).hexdigest(),
        "content": content,
    }


def export_v6b_tycoon_world_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    """Export V6B Master Prompt pack (Markdown + XML) to prompts/ and workspace root."""
    root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    md = compile_v6b_tycoon_world_prompt(fmt="markdown", repo_root=repo_root)
    xml_data = compile_v6b_tycoon_world_prompt(fmt="xml", repo_root=repo_root)

    md_path = prompts_dir / "OMNIVERSE_V6B_TYCOON_WORLD_MASTER_PROMPT.md"
    xml_path = prompts_dir / "OMNIVERSE_V6B_TYCOON_WORLD_MASTER_PROMPT.xml"
    supreme_path = root / "THE_SUPREME_V6B_TYCOON_WORLD_MASTER_PROMPT.md"

    md_path.write_text(md["content"], encoding="utf-8", newline="\n")
    xml_path.write_text(xml_data["content"], encoding="utf-8", newline="\n")
    supreme_path.write_text(md["content"], encoding="utf-8", newline="\n")

    return {
        "version": V6B_VERSION_TAG,
        "markdown_bytes": md["byte_count"],
        "markdown_sha256": md["sha256"],
        "xml_bytes": xml_data["byte_count"],
        "xml_sha256": xml_data["sha256"],
        "files": [str(md_path), str(xml_path), str(supreme_path)],
    }
