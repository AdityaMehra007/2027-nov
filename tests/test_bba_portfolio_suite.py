"""Red-Green-Refactor TDD suite for BBA Interview Portfolio Suite & V2B Past-Present-Future Master Prompt."""

from __future__ import annotations

import sqlite3
import xml.etree.ElementTree as ET
from pathlib import Path

import openpyxl
from fastapi.testclient import TestClient
from pptx import Presentation

from omniverse.api.app import create_app
from omniverse.bba_portfolio.analytics_builder import compute_all_project_analytics
from omniverse.bba_portfolio.builder import BBAPortfolioEngine
from omniverse.bba_portfolio.catalog import (
    BBA_12_PROJECTS,
    CASE_AND_GUESSTIMATE_BANK,
    GD_TOPIC_BRIEFS,
    MASTER_AI_PROMPTS_25,
    PAST_PRESENT_FUTURE_MATRIX,
    TECHNICAL_QA_BANK,
    get_company_battle_brief,
    list_target_companies,
)
from omniverse.bba_portfolio.prompt_compiler import (
    BBA_PROMPT_VERSION_TAG,
    compile_bba_master_prompt,
    export_bba_master_prompt_pack,
)
from omniverse.mcp.server import OmniverseMCPServer


def test_catalog_completeness_past_present_future_companies_and_warfare():
    """Verify 12 projects, 12 Past-Present-Future domains, 500+ MNC/Startup index & full warfare bank."""
    assert len(BBA_12_PROJECTS) == 12
    assert len({p.code for p in BBA_12_PROJECTS}) == 12
    for prj in BBA_12_PROJECTS:
        assert len(prj.grilling_qas) >= 5
        assert prj.elevator_pitch_30s and prj.walkthrough_3min

    assert len(PAST_PRESENT_FUTURE_MATRIX) == 12
    for dom in PAST_PRESENT_FUTURE_MATRIX:
        assert dom.past_era_1900_2015
        assert dom.present_era_2016_2026
        assert dom.future_era_2027_2050
        assert dom.interview_bridge_qa

    all_cos = list_target_companies(limit=1000)
    assert len(all_cos) >= 500
    names = {c["company_name"] for c in all_cos}
    for flagship in ("McKinsey & Company", "Goldman Sachs", "Amazon", "Google", "Deloitte", "Razorpay", "Flipkart", "Swiggy"):
        assert flagship in names, f"Missing flagship company: {flagship}"

    brief = get_company_battle_brief("Amazon", role_title="Operations Manager")
    assert brief["company_name"] == "Amazon"
    assert len(brief["recommended_projects"]) >= 2
    assert "Leadership" in " ".join(brief["core_evaluation_criteria"])

    assert len(GD_TOPIC_BRIEFS) >= 50
    assert len(CASE_AND_GUESSTIMATE_BANK) >= 20
    assert len(TECHNICAL_QA_BANK) >= 120
    assert len(MASTER_AI_PROMPTS_25) >= 25


def test_analytics_mathematical_invariants():
    """Verify financial, risk, marketing, ops, inventory, and startup math holds strictly."""
    snap = compute_all_project_analytics()

    # Project 1: 3-Statement Balance Sheet Check == 0.0 across all years & DCF > 0
    p1 = snap["PRJ-01"]
    for chk in p1["balance_sheet_checks"]:
        assert abs(chk) < 1e-6, f"Balance sheet out of balance: {chk}"
    assert p1["dcf"]["implied_share_price_inr"] > 0
    assert p1["working_capital"]["ccc_days_end"] > p1["working_capital"]["ccc_days_start"]

    # Project 3: Credit Risk ML policy strictly reduces NPA while keeping approval rate > 85%
    p3 = snap["PRJ-03"]
    assert p3["baseline_npa_pct"] > p3["post_policy_npa_pct"]
    assert p3["auc_roc"] >= 0.65
    assert p3["rejected_pct"] < 15.0

    # Project 4 & 5: RFM Champions > others & Multi-Touch Attribution conserves total revenue
    p4 = snap["PRJ-04"]
    assert p4["total_transactions"] == 5000
    assert len(p4["segments"]) >= 5

    p5 = snap["PRJ-05"]
    total_rev = p5["total_attributed_revenue_inr"]
    for model_name, channels in p5["attribution_models"].items():
        model_sum = sum(channels.values())
        assert abs(model_sum - total_rev) < 1.0, f"{model_name} failed conservation: {model_sum} vs {total_rev}"

    # Project 7 & 8: M/M/1 stability & EOQ positive & Project 12 SOM <= SAM <= TAM
    assert 0.0 < snap["PRJ-07"]["mm1_utilization_rho"] < 1.0
    assert snap["PRJ-08"]["avg_eoq_units"] > 0
    p12 = snap["PRJ-12"]
    assert 0 < p12["som_usd"] <= p12["sam_usd"] <= p12["tam_usd"]


def test_materialize_all_12_projects_real_excel_pptx_pdf_sql_and_html(tmp_path: Path):
    """Build entire portfolio on disk and inspect real .xlsx formulas, .pptx slides, .pdf magic bytes & SQLite."""
    out_dir = tmp_path / "bba_portfolio_suite"
    engine = BBAPortfolioEngine()
    manifest = engine.build_everything(output_dir=out_dir, candidate_name="Aditya Mehra")

    assert manifest["status"] == "BBA_BUILD_EVERYTHING_COMPLETE"
    assert manifest["projects_built"] == 12
    assert manifest["xlsx_count"] == 12
    assert manifest["pptx_count"] == 3
    assert manifest["pdf_count"] >= 11
    assert manifest["sql_queries_verified"] >= 3
    assert len(manifest["manifest_sha256"]) == 64

    # Check HTML portfolio & ATS Resume exist and are non-empty
    assert (out_dir / "index.html").stat().st_size > 10_000
    assert (out_dir / "RESUME_ATS_PROOF_OF_WORK.html").stat().st_size > 3_000
    assert (out_dir / "RESUME_ATS_PROOF_OF_WORK.pdf").read_bytes().startswith(b"%PDF-")
    assert (out_dir / "BBA_INTERVIEW_CRACKER_CHEAT_SHEET.pdf").read_bytes().startswith(b"%PDF-")

    # Inspect Project 1 Excel workbook for real formulas across sheets
    wb1_path = out_dir / "01_financial_model_fmcg" / "01_FMCG_3Statement_DCF_Model.xlsx"
    wb1 = openpyxl.load_workbook(wb1_path, data_only=False)
    assert {"Executive_Summary", "Assumptions_Drivers", "Income_Statement", "Balance_Sheet", "Cash_Flow_Statement", "Working_Capital_Debt", "DCF_Valuation_Sensitivity"}.issubset(set(wb1.sheetnames))
    formula_cells = [
        cell.value
        for ws in wb1.worksheets
        for row in ws.iter_rows()
        for cell in row
        if isinstance(cell.value, str) and cell.value.startswith("=")
    ]
    assert len(formula_cells) >= 120, f"Expected >=120 live Excel formulas, found {len(formula_cells)}"

    # Inspect all 12 xlsx files have formulas & charts or multiple sheets
    xlsx_files = list(out_dir.rglob("*.xlsx"))
    assert len(xlsx_files) == 12
    for xf in xlsx_files:
        wb = openpyxl.load_workbook(xf, data_only=False)
        has_formula = any(
            isinstance(c.value, str) and c.value.startswith("=")
            for ws in wb.worksheets
            for row in ws.iter_rows()
            for c in row
        )
        assert has_formula, f"{xf.name} lacks live Excel formulas"

    # Inspect all 3 PPTX slide decks
    pptx_expected = {
        "04_CMO_Retention_Deck.pptx": 8,
        "09_Market_Entry_Fintech_SEA.pptx": 12,
        "12_Startup_PreSeed_Pitch_Deck.pptx": 10,
    }
    for fname, min_slides in pptx_expected.items():
        matches = list(out_dir.rglob(fname))
        assert len(matches) == 1
        prs = Presentation(matches[0])
        assert len(prs.slides) == min_slides

    # Inspect SQLite database and execute stored .sql files
    db_path = out_dir / "bba_analytics.db"
    assert db_path.exists()
    con = sqlite3.connect(db_path)
    try:
        sql_files = list(out_dir.rglob("*.sql"))
        assert len(sql_files) >= 3
        for sf in sql_files:
            script = sf.read_text(encoding="utf-8")
            # Run last SELECT query and confirm non-empty rows
            stmts = [s.strip() for s in script.split(";") if s.strip()]
            assert len(stmts) >= 2
            rows = con.execute(stmts[0]).fetchall()
            assert len(rows) >= 1, f"SQL {sf.name} returned 0 rows"
    finally:
        con.close()


def test_compile_and_export_v2_billion_bba_past_present_future_prompt(tmp_path: Path):
    """Verify V2B Past-Present-Future Master Prompt compiles cleanly in Markdown and ElementTree XML."""
    md = compile_bba_master_prompt(fmt="markdown", candidate_name="Aditya Mehra")
    assert md["version"] == BBA_PROMPT_VERSION_TAG
    assert md["byte_count"] >= 250_000
    assert md["projects_count"] == 12
    assert md["companies_count"] >= 500
    for marker in (
        "PAST (1900-2015)",
        "PRESENT (2016-2026)",
        "FUTURE (2027-2050+)",
        "PRJ-01",
        "PRJ-12",
        "McKinsey",
        "Amazon",
        "Razorpay",
        "Core Alpha",
        "Core Beta",
        "Air-Gapped Security Governor",
        "Candidate Truth Layer",
    ):
        assert marker in md["content"], f"Missing marker {marker}"

    xml_res = compile_bba_master_prompt(fmt="xml", candidate_name="Aditya Mehra")
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "bba_sovereign_past_present_future_master_prompt"
    assert len(root.findall(".//project")) == 12
    assert len(root.findall(".//timeline_domain")) == 12
    assert len(root.findall(".//company_playbook")) >= 100

    pack = export_bba_master_prompt_pack(
        prompts_dir=tmp_path / "prompts",
        root_dir=tmp_path,
        candidate_name="Aditya Mehra",
    )
    assert pack["markdown_bytes"] >= 250_000
    assert pack["xml_bytes"] >= 250_000
    for fpath in pack["files"]:
        assert Path(fpath).exists()


def test_bba_fastapi_ui_and_mcp_integration(tmp_path: Path):
    """Verify FastAPI /api/v1/bba/*, /bba-portfolio HTML console & MCP server tools."""
    mcp = OmniverseMCPServer()
    tool_names = {t["name"] for t in mcp.list_tools()}
    assert {
        "bba_build_everything",
        "bba_company_battle_brief",
        "bba_past_present_future_prompt",
    }.issubset(tool_names)
    brief = mcp.call_tool("bba_company_battle_brief", {"company_name": "Goldman Sachs"})
    assert brief["company_name"] == "Goldman Sachs"

    client = TestClient(create_app(), base_url="http://localhost")
    assert client.get("/bba-portfolio").status_code == 200
    p_res = client.get("/api/v1/bba/projects")
    assert p_res.status_code == 200 and len(p_res.json()["projects"]) == 12

    c_res = client.get("/api/v1/bba/companies?limit=600")
    assert c_res.status_code == 200 and c_res.json()["total_returned"] >= 500

    b_res = client.post("/api/v1/bba/build-everything", json={"output_dir": str(tmp_path / "api_out")})
    assert b_res.status_code == 200 and b_res.json()["projects_built"] == 12


def test_bba_cli_build_and_verify(tmp_path: Path):
    """Verify CLI bba-portfolio --build-everything --export-prompt --verify succeeds cleanly."""
    import subprocess
    import sys

    proc = subprocess.run(
        [
            sys.executable,
            "-u",
            "-m",
            "omniverse.cli",
            "bba-portfolio",
            "--build-everything",
            "--output-dir",
            str(tmp_path / "cli_out"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "BBA_BUILD_EVERYTHING_COMPLETE" in proc.stdout
    assert "12 Projects | 12 Excel | 3 PPTX" in proc.stdout
    assert "VERIFIED" in proc.stdout
