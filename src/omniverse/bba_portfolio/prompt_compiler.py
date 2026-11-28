"""V2,000,000,000.0 BBA-SOVEREIGN Past-Present-Future Master Prompt Compiler (Markdown + ElementTree XML)."""

from __future__ import annotations

import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List
from xml.sax.saxutils import escape as xml_escape

from omniverse.bba_portfolio.analytics_builder import compute_all_project_analytics
from omniverse.bba_portfolio.catalog import (
    APTITUDE_FORMULAS_25,
    BBA_12_PROJECTS,
    BEHAVIORAL_STAR_BANK_30,
    CASE_AND_GUESSTIMATE_BANK,
    FLAGSHIP_COMPANY_PLAYBOOKS,
    GD_TOPIC_BRIEFS,
    MASTER_AI_PROMPTS_25,
    OUTREACH_TEMPLATES_10,
    PAST_PRESENT_FUTURE_MATRIX,
    TECHNICAL_QA_BANK,
    list_target_companies,
)

BBA_PROMPT_VERSION_TAG = "V2,000,000,000.0-BBA-SOVEREIGN-PAST-PRESENT-FUTURE-OMNIVERSE"
BBA_PROMPT_XML_VERSION = "2000000000.0-BBA-SOVEREIGN-PAST-PRESENT-FUTURE-OMNIVERSE"


def _build_bba_markdown(candidate_name: str, analytics: Dict[str, Any] | None = None) -> str:
    snap = analytics or compute_all_project_analytics()
    companies = list_target_companies(limit=600)

    lines: List[str] = [
        f"# OMNIVERSE {BBA_PROMPT_VERSION_TAG}: THE SUPREME PAST-PRESENT-FUTURE BBA INTERVIEW, FORTUNE 500 MNC & STARTUP DOMINATION CODEX",
        "",
        f"**Candidate Entity:** `{candidate_name}`  ",
        f"**Lineage Crown:** `V10` -> `V100` -> `V10k` -> `V100k` -> `V1M` -> `V10M` -> `V100M` -> `V200M (Bengaluru)` -> `V1B (Apex Atlas)` -> **`{BBA_PROMPT_VERSION_TAG}`**  ",
        f"**Complete Scope:** `{len(BBA_12_PROJECTS)}` Runnable Proof-of-Work Projects (12 Formula Excel + 3 PPTX + 11 PDF + SQLite DB) · `{len(PAST_PRESENT_FUTURE_MATRIX)}` Past-Present-Future Business Domains (`1900 -> 2026 -> 2050+`) · `{len(companies)}+` Fortune 500 MNCs, GCCs & High-Growth Startups (`{len(FLAGSHIP_COMPANY_PLAYBOOKS)}` Deep Playbooks) · `{len(APTITUDE_FORMULAS_25)}` Aptitude Shortcuts · `{len(GD_TOPIC_BRIEFS)}` GD Briefs · `{len(CASE_AND_GUESSTIMATE_BANK)}` Worked Cases & Guesstimates · `{len(TECHNICAL_QA_BANK)}` Technical Q&As · `{len(BEHAVIORAL_STAR_BANK_30)}` STAR & Negotiation Scripts · `{len(OUTREACH_TEMPLATES_10)}` Outreach Templates · `{len(MASTER_AI_PROMPTS_25)}` AI Prompts  ",
        "",
        "---",
        "",
        "## PART 0: V2,000,000,000.0 CONSTITUTIONAL DIRECTIVE & REALITY GUARANTEES",
        "",
        "```markdown",
        f"You are initialized as {BBA_PROMPT_VERSION_TAG} CAREER ARCHITECT, INTERVIEW GRANDMASTER & COMMERCIAL STRATEGIST for {candidate_name}.",
        "",
        "EXECUTION CONSTITUTION:",
        "1. PAST -> PRESENT -> FUTURE CONTINUUM: Anchor every interview answer and project deliverable across classical business fundamentals (PAST 1900-2015), modern analytical execution (PRESENT 2016-2026), and autonomous AI-native enterprise paradigms (FUTURE 2027-2050+).",
        "2. PROOF-OF-WORK OVER BUZZWORDS: Never claim Excel, SQL, Strategy, or Finance merely as resume words. Cite exact models (PRJ-01..PRJ-12), verified calculations, Balance Sheet checks (0.00), Logistic Regression AUC, 5-model Attribution conservation, M/M/1 queue math, and SCR/Sequoia decks.",
        "3. CANDIDATE TRUTH LAYER & ZERO FABRICATION: Enforce strict SHA-256 verification for every real credential and label portfolio simulations transparently (`SIMULATED_PORTFOLIO_DATASET`).",
        "4. DUAL-CORE ENTERPRISE FLUENCY (GLOSSARY.md): Bridge BBA management acumen seamlessly into Core Alpha (Autonomous Commerce), Core Beta (Aether Resilience Fabric), Air-Gapped Security Governor HITL controls (`PendingActionsQueue`), and Reconciled Collected Revenue vs Pipeline Value discipline.",
        "```",
        "",
        "---",
        "",
        "## PART I: PAST (1900-2015) -> PRESENT (2016-2026) -> FUTURE (2027-2050+) EVOLUTION MATRIX",
        "",
        "| ID | Business Domain | PAST (1900-2015) Foundations | PRESENT (2016-2026) Execution Stack | FUTURE (2027-2050+) Autonomous Horizon | Core Frameworks | Interview Bridge Question & Answer |",
        "|---|---|---|---|---|---|---|",
    ]
    for dom in PAST_PRESENT_FUTURE_MATRIX:
        iq, ia = dom.interview_bridge_qa
        lines.append(
            f"| `{dom.domain_id}` | **{dom.domain_name}** | {dom.past_era_1900_2015} | {dom.present_era_2016_2026} | "
            f"{dom.future_era_2027_2050} | `{', '.join(dom.core_frameworks)}` | **Q:** {iq} **A:** {ia} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART II: ALL 12 FULL-STACK PROOF-OF-WORK PORTFOLIO PROJECTS (`PRJ-01`–`PRJ-12`)",
            "",
        ]
    )
    for prj in BBA_12_PROJECTS:
        lines.extend(
            [
                f"### {prj.code}: {prj.title} (`{prj.folder_name}`)",
                f"- **Domain:** `{prj.domain}` | **Target Roles:** {', '.join(prj.target_roles)}",
                f"- **Target Companies:** {', '.join(prj.target_companies)}",
                f"- **Tools & Deliverables:** `{' · '.join(prj.deliverable_files)}` (`{' | '.join(prj.tools)}`)",
                f"- **Business Problem:** {prj.business_problem}",
                f"- **Verified Metrics:** {' | '.join(prj.headline_metrics)}",
                f"- **30-Second Elevator Pitch:** \"{prj.elevator_pitch_30s}\"",
                f"- **3-Minute Walkthrough:** {prj.walkthrough_3min}",
                "",
                "| # | Cross-Examination Grilling Question | Gold-Standard Answer |",
                "|---:|---|---|",
            ]
        )
        for q_i, (gq, ga) in enumerate(prj.grilling_qas, start=1):
            lines.append(f"| {q_i} | {gq} | {ga} |")
        lines.append("")

    p1, p3, p4, p5, p7, p8, p9, p10, p11, p12 = (
        snap["PRJ-01"], snap["PRJ-03"], snap["PRJ-04"], snap["PRJ-05"], snap["PRJ-07"],
        snap["PRJ-08"], snap["PRJ-09"], snap["PRJ-10"], snap["PRJ-11"], snap["PRJ-12"],
    )
    lines.extend(
        [
            "### Verified Quantitative Telemetry Snapshot (Live Engine Output)",
            f"- **PRJ-01 DCF:** Implied Share Price `INR {p1['dcf']['implied_share_price_inr']}` vs Market `INR {p1['dcf']['current_market_price_inr']}` | Max BS Error `{max(abs(x) for x in p1['balance_sheet_checks']):.6f}`",
            f"- **PRJ-03 Credit Risk:** Logistic AUC `{p3['auc_roc']}` | NPA `{p3['baseline_npa_pct']}% -> {p3['post_policy_npa_pct']}%` (`{p3['rejected_pct']}%` rejected)",
            f"- **PRJ-04 RFM & PRJ-05 Attribution:** `{p4['total_transactions']}` txns | Total Attributed Revenue Conserved `INR {p5['total_attributed_revenue_inr']:,.2f}`",
            f"- **PRJ-07 Ops & PRJ-08 Inventory:** Baseline OTIF `{p7['baseline_otif_pct']}%` | M/M/1 Wait `{p7['mm1_baseline_wait_min']} -> {p7['mm1_staggered_wait_min']} min` | Avg EOQ `{p8['avg_eoq_units']}` units",
            f"- **PRJ-09 Strategy, PRJ-10 ERP, PRJ-11 HR & PRJ-12 Startup:** SEA IRR `{p9['projected_irr_pct']}%` | ERP 5Y NPV `INR {p10['npv_lakh']}L` | HR Retention ROI `{p11['retention_roi_x']}x` | Startup LTV:CAC `{p12['ltv_cac_ratio']}x`",
            "",
            "---",
            "",
            f"## PART III: COMPLETE {len(companies)}+ FORTUNE 500 MNCs, GCCs & STARTUPS CRACKING MATRIX",
            "",
            "| # | Company | Tier | Sector | Region | BBA Roles | Funnel Rounds | Edge Projects | Winning Strategy & Smart Questions |",
            "|---:|---|---|---|---|---|---|---|---|",
        ]
    )
    for comp in companies:
        roles = ", ".join(comp["bba_roles"][:3])
        rounds = " -> ".join(comp["hiring_funnel_rounds"])
        projs = ", ".join(comp["recommended_projects"])
        qs = " / ".join(comp["smart_interviewer_questions"][:2])
        lines.append(
            f"| {comp['rank']} | **{comp['company_name']}** | `{comp['tier']}` | {comp['sector']} | {comp['region']} | {roles} | {rounds} | `{projs}` | {comp['winning_angle']} *Ask:* {qs} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART IV: COMPLETE 6-ROUND INTERVIEW WARFARE ENCYCLOPEDIA",
            "",
            "### A. 25 Quantitative Aptitude & Business Math Shortcuts",
            "| Formula / Concept | Equation | Mental Math Example |",
            "|---|---|---|",
        ]
    )
    for name, eq, ex in APTITUDE_FORMULAS_25:
        lines.append(f"| **{name}** | `{eq}` | {ex} |")

    lines.extend(
        [
            "",
            "### B. 50 Group Discussion (GD) Topic Battle Cards",
            "| ID | Category | Topic | For Argument | Against Argument | Data Anchor | 4C Synthesis |",
            "|---|---|---|---|---|---|---|",
        ]
    )
    for gd in GD_TOPIC_BRIEFS:
        lines.append(
            f"| `{gd['id']}` | `{gd['category']}` | {gd['topic']} | {gd['for_point']} | {gd['against_point']} | {gd['data_anchor']} | {gd['conclusion_4c']} |"
        )

    lines.extend(
        [
            "",
            "### C. 20 Worked Consulting Cases & Guesstimates",
            "| ID | Type | Case / Guesstimate Prompt | MECE Structure | Winning Synthesis |",
            "|---|---|---|---|---|",
        ]
    )
    for cs in CASE_AND_GUESSTIMATE_BANK:
        lines.append(f"| `{cs['id']}` | `{cs['type']}` | {cs['prompt']} | {cs['mece_structure']} | {cs['answer_summary']} |")

    lines.extend(
        [
            "",
            f"### D. {len(TECHNICAL_QA_BANK)} Technical Domain Oral Examination Q&As (8 Business Disciplines)",
            "| ID | Domain | Technical Interview Question | Gold-Standard Answer |",
            "|---|---|---|---|",
        ]
    )
    for tq in TECHNICAL_QA_BANK:
        lines.append(f"| `{tq['id']}` | `{tq['domain']}` | {tq['question']} | {tq['gold_answer']} |")

    lines.extend(
        [
            "",
            f"### E. {len(BEHAVIORAL_STAR_BANK_30)} Behavioral STAR Blueprints (Amazon 16 LPs + Universal HR + Negotiation)",
            "| ID | Category | Interview Prompt | Gold-Standard STAR / Negotiation Blueprint |",
            "|---|---|---|---|",
        ]
    )
    for st in BEHAVIORAL_STAR_BANK_30:
        lines.append(f"| `{st['id']}` | `{st['category']}` | {st['prompt']} | {st['star_outline']} |")

    lines.extend(["", "### F. 10 Cold Email & LinkedIn Referral Templates"])
    for ot in OUTREACH_TEMPLATES_10:
        lines.append(f"- **`{ot['id']}` ({ot['channel']} -> {ot['target']}):** {ot['template']}")

    lines.extend(
        [
            "",
            "---",
            "",
            f"## PART V: {len(MASTER_AI_PROMPTS_25)} MASTER AI PROMPTS (PAST-PRESENT-FUTURE ARSENAL)",
            "",
        ]
    )
    for prm in MASTER_AI_PROMPTS_25:
        lines.extend(
            [
                f"### {prm['id']}: {prm['title']}",
                "```text",
                prm["prompt"],
                "```",
                "",
            ]
        )

    return "\n".join(lines) + "\n"


def _build_bba_xml(candidate_name: str, analytics: Dict[str, Any] | None = None) -> str:
    snap = analytics or compute_all_project_analytics()
    companies = list_target_companies(limit=600)
    q_map = {'"': "&quot;"}

    parts: List[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<bba_sovereign_past_present_future_master_prompt version="{BBA_PROMPT_XML_VERSION}">',
        "  <constitutional_directive>",
        f"    <candidate_name>{xml_escape(candidate_name)}</candidate_name>",
        f"    <projects_count>{len(BBA_12_PROJECTS)}</projects_count>",
        f"    <companies_count>{len(companies)}</companies_count>",
        "    <policy>Candidate Truth Layer SHA-256 + Air-Gapped Security Governor + Core Alpha / Core Beta</policy>",
        "  </constitutional_directive>",
        f'  <past_present_future_domains count="{len(PAST_PRESENT_FUTURE_MATRIX)}">',
    ]
    for dom in PAST_PRESENT_FUTURE_MATRIX:
        parts.append(
            f'    <timeline_domain id="{xml_escape(dom.domain_id, q_map)}" name="{xml_escape(dom.domain_name, q_map)}">'
            f"<past>{xml_escape(dom.past_era_1900_2015)}</past>"
            f"<present>{xml_escape(dom.present_era_2016_2026)}</present>"
            f"<future>{xml_escape(dom.future_era_2027_2050)}</future>"
            f"<bridge_q>{xml_escape(dom.interview_bridge_qa[0])}</bridge_q>"
            f"<bridge_a>{xml_escape(dom.interview_bridge_qa[1])}</bridge_a>"
            "</timeline_domain>"
        )
    parts.append("  </past_present_future_domains>")

    parts.append(f'  <portfolio_projects count="{len(BBA_12_PROJECTS)}">')
    for prj in BBA_12_PROJECTS:
        parts.append(
            f'    <project code="{xml_escape(prj.code, q_map)}" slug="{xml_escape(prj.slug, q_map)}" domain="{xml_escape(prj.domain, q_map)}">'
            f"<title>{xml_escape(prj.title)}</title>"
            f"<problem>{xml_escape(prj.business_problem)}</problem>"
            f"<pitch_30s>{xml_escape(prj.elevator_pitch_30s)}</pitch_30s>"
            f"<walkthrough_3min>{xml_escape(prj.walkthrough_3min)}</walkthrough_3min>"
            "</project>"
        )
    parts.append("  </portfolio_projects>")

    parts.append(f'  <target_companies count="{len(companies)}">')
    for comp in companies:
        parts.append(
            f'    <company_playbook rank="{comp["rank"]}" tier="{xml_escape(str(comp["tier"]), q_map)}" sector="{xml_escape(str(comp["sector"]), q_map)}">'
            f"<name>{xml_escape(str(comp['company_name']))}</name>"
            f"<roles>{xml_escape(', '.join(comp['bba_roles']))}</roles>"
            f"<recommended_projects>{xml_escape(', '.join(comp['recommended_projects']))}</recommended_projects>"
            f"<winning_angle>{xml_escape(str(comp['winning_angle']))}</winning_angle>"
            "</company_playbook>"
        )
    parts.append("  </target_companies>")

    parts.append(f'  <technical_qa_bank count="{len(TECHNICAL_QA_BANK)}">')
    for tq in TECHNICAL_QA_BANK:
        parts.append(
            f'    <qa id="{xml_escape(tq["id"], q_map)}" domain="{xml_escape(tq["domain"], q_map)}">'
            f"<q>{xml_escape(tq['question'])}</q><a>{xml_escape(tq['gold_answer'])}</a></qa>"
        )
    parts.append("  </technical_qa_bank>")

    parts.append(f'  <master_ai_prompts count="{len(MASTER_AI_PROMPTS_25)}">')
    for prm in MASTER_AI_PROMPTS_25:
        parts.append(
            f'    <ai_prompt id="{xml_escape(prm["id"], q_map)}" title="{xml_escape(prm["title"], q_map)}">'
            f"{xml_escape(prm['prompt'])}</ai_prompt>"
        )
    parts.append("  </master_ai_prompts>")
    parts.append(f'  <verified_metrics_digest prj01_share_inr="{snap["PRJ-01"]["dcf"]["implied_share_price_inr"]}" prj03_auc="{snap["PRJ-03"]["auc_roc"]}"/>')
    parts.append("</bba_sovereign_past_present_future_master_prompt>")
    return "\n".join(parts) + "\n"


def compile_bba_master_prompt(
    *,
    fmt: str = "markdown",
    candidate_name: str = "Aditya Mehra",
    analytics: Dict[str, Any] | None = None,
) -> Dict[str, Any]:
    """Compile V2,000,000,000.0 BBA Past-Present-Future Master Prompt in Markdown or ElementTree XML."""
    norm = fmt.strip().lower()
    snap = analytics or compute_all_project_analytics()
    companies = list_target_companies(limit=600)
    if norm in ("md", "markdown"):
        body = _build_bba_markdown(candidate_name, snap)
        out_fmt = "markdown"
    elif norm == "xml":
        body = _build_bba_xml(candidate_name, snap)
        out_fmt = "xml"
    else:
        raise ValueError(f"Unsupported fmt={fmt!r}; expected 'markdown' or 'xml'")

    raw = body.encode("utf-8")
    return {
        "version": BBA_PROMPT_VERSION_TAG,
        "format": out_fmt,
        "candidate_name": candidate_name,
        "projects_count": len(BBA_12_PROJECTS),
        "domains_count": len(PAST_PRESENT_FUTURE_MATRIX),
        "companies_count": len(companies),
        "technical_qa_count": len(TECHNICAL_QA_BANK),
        "prompts_count": len(MASTER_AI_PROMPTS_25),
        "line_count": body.count("\n"),
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": body,
    }


def export_bba_master_prompt_pack(
    *,
    prompts_dir: Path | str = Path("prompts"),
    root_dir: Path | str = Path("."),
    candidate_name: str = "Aditya Mehra",
    analytics: Dict[str, Any] | None = None,
) -> Dict[str, Any]:
    """Export ElementTree-validated XML and Markdown Past-Present-Future Master Prompts."""
    p_dir = Path(prompts_dir)
    r_dir = Path(root_dir)
    p_dir.mkdir(parents=True, exist_ok=True)
    r_dir.mkdir(parents=True, exist_ok=True)

    snap = analytics or compute_all_project_analytics()
    md_res = compile_bba_master_prompt(fmt="markdown", candidate_name=candidate_name, analytics=snap)
    xml_res = compile_bba_master_prompt(fmt="xml", candidate_name=candidate_name, analytics=snap)
    ET.fromstring(xml_res["content"])

    md_path = p_dir / "BBA_CAREER_V2B_PAST_PRESENT_FUTURE_MASTER_PROMPT.md"
    xml_path = p_dir / "BBA_CAREER_V2B_PAST_PRESENT_FUTURE_MASTER_PROMPT.xml"
    root_md = r_dir / "THE_SUPREME_BBA_PAST_PRESENT_FUTURE_MASTER_PROMPT.md"

    md_path.write_text(md_res["content"], encoding="utf-8")
    xml_path.write_text(xml_res["content"], encoding="utf-8")
    root_md.write_text(md_res["content"], encoding="utf-8")

    return {
        "version": BBA_PROMPT_VERSION_TAG,
        "candidate_name": candidate_name,
        "markdown_bytes": md_res["byte_count"],
        "markdown_sha256": md_res["sha256"],
        "xml_bytes": xml_res["byte_count"],
        "xml_sha256": xml_res["sha256"],
        "projects_count": md_res["projects_count"],
        "companies_count": md_res["companies_count"],
        "files": [
            str(md_path.resolve()),
            str(xml_path.resolve()),
            str(root_md.resolve()),
        ],
    }
