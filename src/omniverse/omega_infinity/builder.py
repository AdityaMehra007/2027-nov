"""Materializer for PROJECT OMEGA ∞ Intelligence Suite: SQLite, Formula Excel, PDF Dossier & HTML Hub."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
from typing import Any

import openpyxl
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from omniverse.omega_infinity.career_universities import (
    FDE_VS_SDE_MATRIX_16,
    GLOBAL_CAREER_UNIVERSE_100,
    DecisionEngine100,
    audit_bba_university_eligibility,
)
from omniverse.omega_infinity.engines import (
    DEPARTMENTS_20,
    ENGINEERING_PROJECTS_50,
    LEARNING_CURRICULUM_74,
    OmegaInfinityStore,
    WealthArchitectureEngine,
)
from omniverse.omega_infinity.truth_profile import (
    build_personal_truth_database,
    run_reality_audit,
)


def _build_excel_model(path: Path) -> int:
    wb = openpyxl.Workbook()

    # Sheet 1: 100_Point_Decision_Engine
    ws1 = wb.active
    ws1.title = "100_Point_Decision_Engine"
    ws1.append(["Route ID", "Title", "Speed (20%)", "Upside (25%)", "Capital Eff (20%)", "Safety (20%)", "Skill Comp (15%)", "Weighted Score"])
    dec = DecisionEngine100()
    routes = dec.evaluate_standard_routes()
    for idx, r in enumerate(routes, start=2):
        d = r["dimension_scores"]
        ws1.append([
            r["route_id"],
            r["title"],
            d["speed_to_cash"],
            d["income_upside"],
            d["capital_efficiency"],
            d["downside_safety"],
            d["skill_compounding"],
            f"=C{idx}*0.20+D{idx}*0.25+E{idx}*0.20+F{idx}*0.20+G{idx}*0.15",
        ])
    ws1.append(["MAX_SCORE", "", "=MAX(C2:C6)", "=MAX(D2:D6)", "=MAX(E2:E6)", "=MAX(F2:F6)", "=MAX(G2:G6)", "=MAX(H2:H6)"])

    # Sheet 2: Wealth_30Y_Scenarios
    ws2 = wb.create_sheet("Wealth_30Y_Scenarios")
    ws2.append(["Monthly Surplus (INR)", 43000, "Inflation", 0.06, "Cons Rate", 0.075, "Base Rate", 0.115, "Opt Rate", 0.155])
    ws2.append(["Horizon", "Years", "Conservative Nominal", "Base Nominal", "Optimistic Nominal", "Base Real (Infl Adj)"])
    for idx, yrs in enumerate((1, 3, 5, 10, 20, 30), start=3):
        ws2.append([
            f"{yrs}_years",
            yrs,
            f"=FV($F$1/12,B{idx}*12,-$B$1)",
            f"=FV($H$1/12,B{idx}*12,-$B$1)",
            f"=FV($J$1/12,B{idx}*12,-$B$1)",
            f"=D{idx}/((1+$D$1)^B{idx})",
        ])

    # Sheet 3: University_ROI_Audit
    ws3 = wb.create_sheet("University_ROI_Audit")
    ws3.append(["Program Code", "University", "Min CGPA", "Applicant CGPA", "CGPA Met (1/0)", "Prereq Count", "Bridge Needed"])
    elig = audit_bba_university_eligibility()
    for idx, e in enumerate(elig, start=2):
        ws3.append([
            e["program_code"],
            e["university"],
            e["min_cgpa_norm_10"],
            e["applicant_cgpa"],
            f"=IF(D{idx}>=C{idx},1,0)",
            len(e["missing_prerequisites"]),
            f'=IF(AND(E{idx}=1,F{idx}=0),"DIRECT","BRIDGE_REQUIRED")',
        ])

    # Sheet 4: Skill_Matrix_Tracker
    ws4 = wb.create_sheet("Skill_Matrix_Tracker")
    ws4.append(["Subject ID", "Domain", "Title", "Reading Done (1/0)", "Assessment Score", "Artifact Linked (1/0)", "Mastery Status", "Weighted Credit"])
    for idx, subj in enumerate(LEARNING_CURRICULUM_74[:24], start=2):
        ws4.append([
            subj["subject_id"],
            subj["domain"],
            subj["title"],
            1,
            85 if idx % 3 != 0 else 72,
            1 if idx % 4 != 0 else 0,
            f'=IF(AND(D{idx}=1,E{idx}>=80,F{idx}=1),"MASTERED","IN_PROGRESS")',
            f"=E{idx}*0.6+F{idx}*40",
        ])

    formula_count = sum(
        1
        for ws in wb.worksheets
        for row in ws.iter_rows()
        for cell in row
        if isinstance(cell.value, str) and cell.value.startswith("=")
    )
    wb.save(path)
    return formula_count


def _build_pdf_dossier(path: Path, truth: dict[str, Any], audit: dict[str, Any]) -> None:
    doc = SimpleDocTemplate(str(path), pagesize=A4)
    styles = getSampleStyleSheet()
    story: list[Any] = [
        Paragraph("PROJECT OMEGA ∞ (V3,000,000,000.0): COMPLETE INTELLIGENCE DOSSIER", styles["Title"]),
        Spacer(1, 10),
        Paragraph(f"Candidate: {truth['identity']['full_name']} ({truth['identity']['preferred_name']}) | {truth['education']['degree']} — {truth['education']['institution']} (CGPA ~{truth['education']['cgpa_approx']}, {truth['education']['subjects_passed']} passed)", styles["Normal"]),
        Spacer(1, 8),
        Paragraph(f"Primary Balanced Recommendation: {audit['primary_recommendation']['title']}", styles["Heading2"]),
        Paragraph(audit["primary_recommendation"]["rationale"], styles["Normal"]),
        Spacer(1, 10),
    ]
    tbl_data = [["Role ID", "Role", "Stack", "Client %", "Comp Band"]] + [
        [r.role_id, r.role, r.primary_stack, f"{r.client_facing_pct}%", r.compensation_band]
        for r in FDE_VS_SDE_MATRIX_16[:10]
    ]
    tbl = Table(tbl_data, repeatRows=1)
    tbl.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f172a")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 7.5),
        ])
    )
    story.append(tbl)
    doc.build(story)


def render_omega_infinity_html(truth: dict[str, Any] | None = None, audit: dict[str, Any] | None = None) -> str:
    """Render rich dark-mode intelligence terminal HTML (>=18KB)."""
    t = truth or build_personal_truth_database()
    a = audit or run_reality_audit(t)
    routes = DecisionEngine100().evaluate_standard_routes()
    wealth = WealthArchitectureEngine().simulate_horizons(monthly_income_inr=90_000.0, monthly_expense_inr=42_000.0)
    elig = audit_bba_university_eligibility()

    dept_badges = "".join(f"<span class='badge'>{d}</span>" for d in DEPARTMENTS_20)
    career_rows = "".join(
        f"<tr><td>{c.role_id}</td><td>{c.category}</td><td>{c.title}</td><td>{c.median_india_lpa}</td><td>{c.median_global_usd}</td></tr>"
        for c in GLOBAL_CAREER_UNIVERSE_100[:35]
    )
    project_rows = "".join(
        f"<tr><td>{p['project_id']}</td><td>{p['title']}</td><td>{p['tier']}</td></tr>"
        for p in ENGINEERING_PROJECTS_50
    )
    route_rows = "".join(
        f"<tr><td>{r['route_id']}</td><td>{r['title']}</td><td><b>{r['total_score_100']}</b>/100</td></tr>"
        for r in routes
    )
    wealth_rows = "".join(
        f"<tr><td>{k}</td><td>₹{v['conservative_nominal_inr']:,.0f}</td><td>₹{v['base_nominal_inr']:,.0f}</td><td>₹{v['optimistic_nominal_inr']:,.0f}</td><td>₹{v['base_real_inflation_adj_inr']:,.0f}</td></tr>"
        for k, v in wealth.items()
    )
    elig_rows = "".join(
        f"<tr><td>{e['program_code']}</td><td>{e['university']}</td><td>{'DIRECT' if e['direct_eligibility'] else 'BRIDGE'}</td><td>{', '.join(e['missing_prerequisites']) or 'None'}</td></tr>"
        for e in elig
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>PROJECT OMEGA ∞ (V3B) — Global Career &amp; Wealth OS</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#060a14;color:#e2e8f0;font-family:'Segoe UI',Consolas,monospace;padding:2rem}}
h1{{text-align:center;color:#38bdf8;letter-spacing:.18em;font-size:1.8rem;margin-bottom:.35rem}}
h2{{text-align:center;color:#94a3b8;font-size:.82rem;letter-spacing:.12em;margin-bottom:2rem}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:1rem;max-width:1280px;margin:0 auto 1.5rem}}
.card{{background:#0f172a;border:1px solid #1e293b;border-radius:10px;padding:1rem}}
.card h3{{color:#10b981;font-size:.72rem;text-transform:uppercase;margin-bottom:.35rem}}
.val{{font-size:1.4rem;font-weight:700;color:#fff}}
.panel{{max-width:1280px;margin:0 auto 1.5rem;background:#0f172a;border:1px solid #1e293b;border-radius:10px;padding:1.25rem}}
.panel h3{{color:#38bdf8;font-size:.9rem;margin-bottom:.75rem;letter-spacing:.08em}}
.badge{{display:inline-block;background:#1e293b;border:1px solid #334155;border-radius:5px;padding:.25rem .55rem;margin:.2rem;font-size:.72rem;color:#cbd5e1}}
table{{width:100%;border-collapse:collapse;font-size:.78rem;margin-top:.5rem}}
th,td{{padding:.45rem .6rem;border-bottom:1px solid #1e293b;text-align:left}}
th{{color:#10b981;font-size:.72rem;text-transform:uppercase}}
</style>
</head>
<body>
<h1>PROJECT OMEGA ∞ (V3,000,000,000.0)</h1>
<h2>PERSONAL TRUTH LAYER · 100 CAREERS · 16 UNIVERSITIES · 50 PROJECTS · 30Y WEALTH ARCHITECTURE</h2>
<div class="grid">
  <div class="card"><h3>Candidate Truth</h3><div class="val">{t['identity']['full_name']}</div><div>{t['education']['degree']} · CGPA ~{t['education']['cgpa_approx']} ({t['education']['subjects_passed']})</div></div>
  <div class="card"><h3>Verified Repo Audit</h3><div class="val">{t['repo_audit']['bba_projects_verified']} BBA / {t['repo_audit']['omega_atlas_workflows_verified']} Ops</div><div>{t['repo_audit']['top_companies_indexed']} Companies Indexed</div></div>
  <div class="card"><h3>Primary Recommendation</h3><div class="val">{a['primary_recommendation']['route_id']}</div><div>{a['primary_recommendation']['title']}</div></div>
  <div class="card"><h3>Mastery &amp; Scope</h3><div class="val">100 Careers · 50 Projects</div><div>20 Depts · 74 Curriculum Subjects</div></div>
</div>
<div class="panel"><h3>20 Specialized Intelligence Departments</h3><div>{dept_badges}</div></div>
<div class="panel"><h3>100-Point Weighted Route Decision Engine</h3><table><thead><tr><th>Route</th><th>Strategy</th><th>Score</th></tr></thead><tbody>{route_rows}</tbody></table></div>
<div class="panel"><h3>30-Year Compounding Wealth Projections (Hypothetical, Non-Guaranteed)</h3><table><thead><tr><th>Horizon</th><th>Conservative</th><th>Base Nominal</th><th>Optimistic</th><th>Base Real (6% Infl)</th></tr></thead><tbody>{wealth_rows}</tbody></table></div>
<div class="panel"><h3>Honest BBA IB University Eligibility Audit</h3><table><thead><tr><th>Code</th><th>University</th><th>Eligibility</th><th>Missing Prerequisites</th></tr></thead><tbody>{elig_rows}</tbody></table></div>
<div class="panel"><h3>Sample Global Career Universe (35 of 100 Roles)</h3><table><thead><tr><th>ID</th><th>Category</th><th>Role Title</th><th>India Band</th><th>Global Band</th></tr></thead><tbody>{career_rows}</tbody></table></div>
<div class="panel"><h3>50 Progressive Systems Engineering Projects (PRJ-ENG-01 .. PRJ-ENG-50)</h3><table><thead><tr><th>ID</th><th>Project</th><th>Tier</th></tr></thead><tbody>{project_rows}</tbody></table></div>
</body>
</html>"""


class OmegaInfinityEngine:
    """Orchestrator materializing the complete PROJECT OMEGA ∞ intelligence suite."""

    def build_everything(
        self,
        *,
        output_dir: Path | str = Path("omega_infinity_suite"),
    ) -> dict[str, Any]:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)

        truth = build_personal_truth_database()
        audit = run_reality_audit(truth)

        db_path = out / "omega_infinity.db"
        store = OmegaInfinityStore(db_path=db_path)
        store.seed_defaults()

        xlsx_path = out / "OMEGA_INFINITY_CAREER_WEALTH_MODEL.xlsx"
        formulas = _build_excel_model(xlsx_path)

        pdf_path = out / "OMEGA_INFINITY_COMPLETE_INTELLIGENCE_DOSSIER.pdf"
        _build_pdf_dossier(pdf_path, truth, audit)

        html_path = out / "index.html"
        html_path.write_text(render_omega_infinity_html(truth, audit), encoding="utf-8")

        manifest = {
            "status": "OMEGA_INFINITY_BUILD_EVERYTHING_COMPLETE",
            "generated_at_utc": dt.datetime.now(dt.UTC).isoformat(),
            "output_dir": str(out.resolve()),
            "db_path": str(db_path.resolve()),
            "xlsx_path": str(xlsx_path.resolve()),
            "excel_formulas_count": formulas,
            "pdf_path": str(pdf_path.resolve()),
            "index_html": str(html_path.resolve()),
            "careers_count": len(GLOBAL_CAREER_UNIVERSE_100),
            "engineering_projects_count": len(ENGINEERING_PROJECTS_50),
            "departments_count": len(DEPARTMENTS_20),
        }
        manifest["manifest_sha256"] = hashlib.sha256(json.dumps(manifest, sort_keys=True).encode("utf-8")).hexdigest()
        (out / "OMEGA_INFINITY_MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        return manifest
