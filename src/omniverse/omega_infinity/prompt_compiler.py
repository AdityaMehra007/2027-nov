"""Unified V3,000,000,000.0 Master Prompt Compiler (PROJECT OMEGA ∞ + Global Money V2B + BBA + Apex V1B)."""

from __future__ import annotations

import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.bba_portfolio.catalog import BBA_12_PROJECTS
from omniverse.global_money.benchmarks import BENCHMARK_RECORDS
from omniverse.global_money.prompt_compiler import compile_global_money_master_prompt
from omniverse.global_money.universe_and_geo import GLOBAL_MONEY_UNIVERSE
from omniverse.megacorp.top1000 import TOP_1000_COMPANIES
from omniverse.omega_infinity.career_universities import (
    EDUCATION_ALTERNATIVES_14,
    FDE_VS_SDE_MATRIX_16,
    GLOBAL_CAREER_UNIVERSE_100,
    GLOBAL_UNIVERSITIES_16,
    DecisionEngine100,
    audit_bba_university_eligibility,
)
from omniverse.omega_infinity.engines import (
    AUXILIARY_SYSTEMS_12,
    DEPARTMENTS_20,
    ENGINEERING_PROJECTS_50,
    FUTURE_RADAR_2030_2050,
    LEARNING_CURRICULUM_74,
    RESUME_VERSIONS_7,
    STARTUP_VERTICALS_17,
    WealthArchitectureEngine,
)
from omniverse.omega_infinity.truth_profile import (
    build_personal_truth_database,
    run_reality_audit,
)

OMEGA_INFINITY_VERSION_TAG = "V3,000,000,000.0-OMEGA-INFINITY-GLOBAL-OS"
OMEGA_INFINITY_XML_VERSION = "3000000000.0-OMEGA-INFINITY-GLOBAL-OS"


def _build_markdown() -> str:
    truth = build_personal_truth_database()
    audit = run_reality_audit(truth)
    routes = DecisionEngine100().evaluate_standard_routes()
    elig = audit_bba_university_eligibility()
    wealth = WealthArchitectureEngine().simulate_horizons(monthly_income_inr=90_000.0, monthly_expense_inr=42_000.0)
    gm_md = compile_global_money_master_prompt(fmt="markdown", include_apex_codex=True)["content"]

    lines: list[str] = [
        f"# PROJECT OMEGA ∞ ({OMEGA_INFINITY_VERSION_TAG}): THE SUPREME UNIFIED GLOBAL CAREER, WEALTH & ANTIGRAVITY MASTER PROMPT",
        "",
        f"**Lineage Crown:** `V1B (Atlas Apex)` + `V2B (Global Money Engine ₹1->₹1L/day & BBA Portfolio)` -> **`{OMEGA_INFINITY_VERSION_TAG}`**",
        f"**Candidate Truth Anchor:** `{truth['identity']['full_name']}` (`{truth['identity']['preferred_name']}`) · `{truth['education']['degree']}` @ `{truth['education']['institution']}` (`CGPA ~{truth['education']['cgpa_approx']}`, `{truth['education']['subjects_passed']}` passed)",
        "**Verified Repo Assets:** `12` BBA Portfolio Projects (`PRJ-01`..`PRJ-12`) · `50` Progressive Engineering Projects (`PRJ-ENG-01`..`PRJ-ENG-50`) · `100` Global Careers · `20` Departments · `74` Curriculum Subjects · `74` Global Income Mechanisms · `1,000` Indexed Companies",
        "",
        "---",
        "",
        "## PART I: PROJECT OMEGA ∞ CONSTITUTION & EPISTEMIC TRUTH MANDATE",
        "",
        "```markdown",
        f"You are initialized as PROJECT OMEGA ∞ ({OMEGA_INFINITY_VERSION_TAG}) inside Google Antigravity.",
        "1. PERSONAL TRUTH & ZERO FABRICATION: Never invent live job URLs, false degrees, or unverified claims. Tag all facts by VerificationStatus.",
        "2. HONEST BBA ELIGIBILITY AUDIT: Flag calculus/linear-algebra/CS prerequisite gaps for MS CS / MFE and pair with accredited bridging pathways.",
        "3. STRICT CASHFLOW VS VALUATION SEPARATION: Keep salary compensation, owner draw, net business profit, ARR, and paper valuation mathematically separate.",
        "4. COMPLETE ANTIGRAVITY EXECUTION: Unify V2,000,000,000.0 Global Money Engine (₹1 -> ₹1,00,000/day) with 20 Departments, 100 Careers, 50 Engineering Projects & 60/24 Automated Workflows.",
        "```",
        "",
        "---",
        "",
        "## PART II: 20 INTELLIGENCE DEPARTMENTS & 12 AUXILIARY SYSTEMS",
        "",
        *(f"{i}. **{d}**" for i, d in enumerate(DEPARTMENTS_20, start=1)),
        "",
        "### Auxiliary Systems (12)",
        *(f"- {s}" for s in AUXILIARY_SYSTEMS_12),
        "",
        "---",
        "",
        "## PART III: 100-POINT WEIGHTED DECISION ENGINE & REALITY AUDIT",
        "",
        f"- **Primary Recommendation:** `{audit['primary_recommendation']['route_id']}` — {audit['primary_recommendation']['title']}",
        "",
        "| Route ID | Strategy | Score / 100 |",
        "|---|---|---:|",
        *(f"| `{r['route_id']}` | {r['title']} | **{r['total_score_100']}** |" for r in routes),
        "",
        "### 5 Immediate Actions & 10 Milestones",
        *audit["immediate_actions_5"],
        *audit["measurable_milestones_10"],
        "",
        "---",
        "",
        "## PART IV: 100 GLOBAL CAREERS, 16-ROLE FDE/SDE MATRIX & BBA UNIVERSITY AUDIT",
        "",
        "| ID | Role | Stack | Client % | Comp Band |",
        "|---|---|---|---:|---|",
        *(f"| `{r.role_id}` | {r.role} | {r.primary_stack} | {r.client_facing_pct}% | {r.compensation_band} |" for r in FDE_VS_SDE_MATRIX_16),
        "",
        "| Code | University | Country | Direct Eligibility | Missing Prereqs | Bridge Pathways |",
        "|---|---|---|---|---|---|",
        *(f"| `{e['program_code']}` | {e['university']} | {e['country']} | `{e['direct_eligibility']}` | {', '.join(e['missing_prerequisites']) or 'None'} | {'; '.join(e['bridging_pathways'])} |" for e in elig),
        "",
        "| Role ID | Category | Title | India Band | Global Band |",
        "|---|---|---|---|---|",
        *(f"| `{c.role_id}` | `{c.category}` | {c.title} | {c.median_india_lpa} | {c.median_global_usd} |" for c in GLOBAL_CAREER_UNIVERSE_100),
        "",
        "### 14 Alternative & Bridging Education Pathways",
        *(f"- `{a['id']}` **{a['pathway']}** ({a['cost_band']}): {a['focus']}" for a in EDUCATION_ALTERNATIVES_14),
        "",
        "---",
        "",
        "## PART V: 74 CURRICULUM SUBJECTS, 12 BBA PROJECTS & 50 ENGINEERING PROJECTS",
        "",
        "### Verified BBA Portfolio Projects (`PRJ-01`..`PRJ-12`)",
        *(f"- `{p.project_id}`: {p.title} ({p.domain})" for p in BBA_12_PROJECTS),
        "",
        "### 50 Progressive Systems Engineering Projects (`PRJ-ENG-01`..`PRJ-ENG-50`)",
        *(f"- `{p['project_id']}` [{p['tier']}]: {p['title']}" for p in ENGINEERING_PROJECTS_50),
        "",
        "### 74 Curriculum Subjects",
        *(f"- `{s['subject_id']}` [{s['domain']}]: {s['title']}" for s in LEARNING_CURRICULUM_74),
        "",
        "### 17 Startup Verticals, 18 Future Tech Radar Horizons & 7 Resume Versions",
        "- **Startup Verticals:** " + ", ".join(STARTUP_VERTICALS_17),
        "- **Future Radar (2030–2050):** " + ", ".join(FUTURE_RADAR_2030_2050),
        "- **Resume Variants:** " + " | ".join(RESUME_VERSIONS_7),
        "",
        "### 30-Year Compounding Wealth Horizons (Hypothetical, Non-Guaranteed)",
        *(f"- **{k}:** Conservative ₹{v['conservative_nominal_inr']:,.0f} | Base ₹{v['base_nominal_inr']:,.0f} | Optimistic ₹{v['optimistic_nominal_inr']:,.0f} | Inflation-Adj ₹{v['base_real_inflation_adj_inr']:,.0f}" for k, v in wealth.items()),
        "",
        "---",
        "",
        "## PART VI+: FULL V2,000,000,000.0 GLOBAL MONEY ENGINE + V1,000,000,000.0 ATLAS-APEX CODEX",
        "",
        gm_md,
    ]
    return "\n".join(lines) + "\n"


def _build_xml() -> str:
    from omniverse.omega_atlas.apex_billion_prompt import compile_apex_billion_prompt

    truth = build_personal_truth_database()
    apex_xml = compile_apex_billion_prompt(fmt="xml")["content"]
    apex_inner = "\n".join(ln for ln in apex_xml.splitlines() if not ln.lstrip().startswith("<?xml"))
    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<project_omega_infinity_master_prompt version="{OMEGA_INFINITY_XML_VERSION}">',
        "  <truth_profile>",
        f"    <full_name>{xml_escape(truth['identity']['full_name'])}</full_name>",
        f"    <institution>{xml_escape(truth['education']['institution'])}</institution>",
        f"    <degree>{xml_escape(truth['education']['degree'])}</degree>",
        "  </truth_profile>",
        f'  <departments count="{len(DEPARTMENTS_20)}">',
        *(f'    <department index="{i}">{xml_escape(d)}</department>' for i, d in enumerate(DEPARTMENTS_20, start=1)),
        "  </departments>",
        f'  <career_universe count="{len(GLOBAL_CAREER_UNIVERSE_100)}">',
        *(f'    <career_role id="{c.role_id}" category="{xml_escape(c.category)}">{xml_escape(c.title)}</career_role>' for c in GLOBAL_CAREER_UNIVERSE_100),
        "  </career_universe>",
        f'  <engineering_projects count="{len(ENGINEERING_PROJECTS_50)}">',
        *(f'    <engineering_project id="{p["project_id"]}" tier="{xml_escape(p["tier"])}">{xml_escape(p["title"])}</engineering_project>' for p in ENGINEERING_PROJECTS_50),
        "  </engineering_projects>",
        f'  <universities count="{len(GLOBAL_UNIVERSITIES_16)}">',
        *(f'    <university code="{u.program_code}">{xml_escape(u.university)} - {xml_escape(u.program_name)}</university>' for u in GLOBAL_UNIVERSITIES_16),
        "  </universities>",
        f'  <curriculum count="{len(LEARNING_CURRICULUM_74)}">',
        *(f'    <subject id="{s["subject_id"]}" domain="{xml_escape(s["domain"])}">{xml_escape(s["title"])}</subject>' for s in LEARNING_CURRICULUM_74),
        "  </curriculum>",
        f'  <global_money_mechanisms count="{len(GLOBAL_MONEY_UNIVERSE)}">',
        *(f'    <mechanism id="{m.mechanism_id}" universe="{xml_escape(m.universe.value)}">{xml_escape(m.name)} :: {xml_escape(m.who_pays)} :: {xml_escape(m.value_created)}</mechanism>' for m in GLOBAL_MONEY_UNIVERSE),
        "  </global_money_mechanisms>",
        f'  <global_benchmarks count="{len(BENCHMARK_RECORDS)}">',
        *(f'    <benchmark id="{b.benchmark_id}" country="{xml_escape(b.country)}" daily_inr="{b.daily_equivalent_inr}">{xml_escape(b.role_title)} ({xml_escape(b.source)})</benchmark>' for b in BENCHMARK_RECORDS),
        "  </global_benchmarks>",
        f'  <top_1000_companies count="{len(TOP_1000_COMPANIES)}">',
        *(
            f'    <company rank="{idx}" sector="{xml_escape(c.sector)}" region="{xml_escape(c.region)}">'
            f"{xml_escape(c.company_name)} :: {xml_escape(c.monetization_mechanism)} :: {xml_escape(c.megacorp_play)}"
            "</company>"
            for idx, c in enumerate(TOP_1000_COMPANIES, start=1)
        ),
        "  </top_1000_companies>",
        apex_inner,
        "</project_omega_infinity_master_prompt>",
    ]
    return "\n".join(parts) + "\n"


def compile_omega_infinity_prompt(*, fmt: str = "markdown") -> dict[str, Any]:
    """Compile the V3,000,000,000.0 PROJECT OMEGA ∞ Master Prompt (Markdown or ElementTree-valid XML)."""
    norm = fmt.strip().lower()
    if norm in ("md", "markdown"):
        content = _build_markdown()
        out_fmt = "markdown"
    elif norm == "xml":
        content = _build_xml()
        out_fmt = "xml"
    else:
        raise ValueError(f"Unsupported fmt={fmt!r}; expected 'markdown' or 'xml'")

    raw = content.encode("utf-8")
    return {
        "version": OMEGA_INFINITY_VERSION_TAG,
        "format": out_fmt,
        "line_count": content.count("\n"),
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def export_omega_infinity_prompt_pack(
    *,
    prompts_dir: Path | str = Path("prompts"),
    root_dir: Path | str = Path("."),
) -> dict[str, Any]:
    """Export validated V3B Markdown and ElementTree-verified XML Master Prompts."""
    p_dir = Path(prompts_dir)
    r_dir = Path(root_dir)
    p_dir.mkdir(parents=True, exist_ok=True)
    r_dir.mkdir(parents=True, exist_ok=True)

    md_res = compile_omega_infinity_prompt(fmt="markdown")
    xml_res = compile_omega_infinity_prompt(fmt="xml")
    ET.fromstring(xml_res["content"])

    md_path = p_dir / "OMNIVERSE_V3B_OMEGA_INFINITY_MASTER_PROMPT.md"
    xml_path = p_dir / "OMNIVERSE_V3B_OMEGA_INFINITY_MASTER_PROMPT.xml"
    root_md = r_dir / "THE_SUPREME_V3B_OMEGA_INFINITY_MASTER_PROMPT.md"

    md_path.write_text(md_res["content"], encoding="utf-8")
    xml_path.write_text(xml_res["content"], encoding="utf-8")
    root_md.write_text(md_res["content"], encoding="utf-8")

    return {
        "version": OMEGA_INFINITY_VERSION_TAG,
        "markdown_bytes": md_res["byte_count"],
        "markdown_sha256": md_res["sha256"],
        "xml_bytes": xml_res["byte_count"],
        "xml_sha256": xml_res["sha256"],
        "files": [str(md_path.resolve()), str(xml_path.resolve()), str(root_md.resolve())],
    }
