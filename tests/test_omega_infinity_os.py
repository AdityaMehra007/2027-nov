"""Red-Green-Refactor TDD suite for PROJECT OMEGA ∞ (V3,000,000,000.0 Global Career & Wealth OS)."""

from __future__ import annotations

import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import openpyxl
from fastapi.testclient import TestClient

from omniverse.api.app import create_app
from omniverse.mcp.server import OmniverseMCPServer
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
    OmegaInfinityStore,
    WealthArchitectureEngine,
)
from omniverse.omega_infinity.prompt_compiler import (
    OMEGA_INFINITY_VERSION_TAG,
    compile_omega_infinity_prompt,
    export_omega_infinity_prompt_pack,
)
from omniverse.omega_infinity.truth_profile import (
    VerificationStatus,
    build_personal_truth_database,
    run_reality_audit,
)


def test_truth_database_epistemic_audit_and_decision_engine():
    """Verify Personal Truth DB separates verified vs user-reported facts and Decision Engine weights sum to 100."""
    truth = build_personal_truth_database(repo_root=Path("."))
    assert truth["identity"]["full_name"] == "Aditya Mehra"
    assert truth["identity"]["preferred_name"] == "Adi"
    assert truth["education"]["cgpa_approx"] == 6.33
    assert truth["education"]["subjects_passed"] == "41/41"
    assert truth["education"]["verification_status"] == VerificationStatus.USER_REPORTED.value

    # Repo audit must detect real verified artifacts honestly without overclaiming
    repo_audit = truth["repo_audit"]
    assert repo_audit["bba_projects_verified"] == 12
    assert repo_audit["omega_atlas_workflows_verified"] == 60
    assert repo_audit["top_companies_indexed"] == 1000

    audit = run_reality_audit(truth)
    assert len(audit["immediate_actions_5"]) == 5
    assert len(audit["measurable_milestones_10"]) == 10
    assert len(audit["alternative_routes_3"]) == 3
    assert audit["primary_recommendation"]["route_id"]

    dec = DecisionEngine100()
    routes = dec.evaluate_standard_routes()
    assert len(routes) >= 5
    for r in routes:
        assert 0.0 <= r["total_score_100"] <= 100.0
        assert sum(r["weights_used"].values()) == 100
    rec = dec.summarize_recommendations(routes)
    assert rec["safest_route"] and rec["highest_upside_route"] and rec["balanced_route"]


def test_career_universe_100_fde_sde_and_bba_university_eligibility():
    """Verify 100 careers, 16-role FDE/SDE matrix, 16 universities, honest BBA gap check & 14 alternatives."""
    assert len(GLOBAL_CAREER_UNIVERSE_100) == 100
    categories = {r.category for r in GLOBAL_CAREER_UNIVERSE_100}
    assert len(categories) == 7  # A..G
    for r in GLOBAL_CAREER_UNIVERSE_100:
        assert r.employee_comp_vs_founder_wealth_separated is True

    assert len(FDE_VS_SDE_MATRIX_16) == 16
    names_16 = {x.role for x in FDE_VS_SDE_MATRIX_16}
    assert {"Forward Deployed Engineer", "Software Development Engineer", "AI Engineer", "Quantitative Researcher"}.issubset(names_16)

    assert len(GLOBAL_UNIVERSITIES_16) >= 16
    assert len(EDUCATION_ALTERNATIVES_14) == 14

    elig = audit_bba_university_eligibility(cgpa=6.33, background="BBA International Business")
    assert len(elig) >= 16
    ms_cs = next(e for e in elig if e["program_code"] == "MS_CS")
    assert ms_cs["direct_eligibility"] is False
    assert "Linear Algebra" in " ".join(ms_cs["missing_prerequisites"])
    assert len(ms_cs["bridging_pathways"]) >= 1


def test_departments_curriculum_50_projects_wealth_and_persistence(tmp_path: Path):
    """Verify 20 departments, 74 subjects, 50 projects, 17 startups, wealth math & strict mastery SQLite gate."""
    assert len(DEPARTMENTS_20) == 20
    assert len(LEARNING_CURRICULUM_74) >= 70
    assert len(ENGINEERING_PROJECTS_50) == 50
    assert len(STARTUP_VERTICALS_17) == 17
    assert len(FUTURE_RADAR_2030_2050) >= 17
    assert len(AUXILIARY_SYSTEMS_12) == 12
    assert len(RESUME_VERSIONS_7) == 7

    # Wealth Engine scenarios: Conservative < Base < Optimistic and Inflation-adjusted < Nominal
    we = WealthArchitectureEngine()
    scenarios = we.simulate_horizons(monthly_income_inr=85_000.0, monthly_expense_inr=42_000.0)
    assert set(scenarios.keys()) == {"1_year", "3_years", "5_years", "10_years", "20_years", "30_years"}
    y10 = scenarios["10_years"]
    assert y10["conservative_nominal_inr"] < y10["base_nominal_inr"] < y10["optimistic_nominal_inr"]
    assert y10["base_real_inflation_adj_inr"] < y10["base_nominal_inr"]
    assert y10["hypothetical_projection_not_guaranteed"] is True

    # SQLite Store mastery invariant: reading alone cannot mark MASTERED
    store = OmegaInfinityStore(db_path=tmp_path / "omega_inf.db")
    store.seed_defaults()
    res_read = store.update_skill_progress("Python", completed_reading=True, assessment_score=0.0, project_artifact_url=None)
    assert res_read["status"] != "MASTERED"
    res_mastered = store.update_skill_progress("Python", completed_reading=True, assessment_score=88.0, project_artifact_url="https://github.com/adi/python-proj")
    assert res_mastered["status"] == "MASTERED"

    # Zero-invented-jobs invariant: no external live job URLs fabricated
    jobs = store.list_job_radar()
    for j in jobs:
        assert j["verification_status"] != "VERIFIED_LIVE_EXTERNAL_POSTING"
        assert j["official_url"] == "REQUIRES_LIVE_OFFICIAL_PORTAL_LOOKUP"


def test_build_everything_omega_infinity_suite_and_v3b_master_prompt(tmp_path: Path):
    """Verify full materialization of Excel/PDF/HTML/DB and V3B Markdown + ElementTree XML prompt."""
    from omniverse.omega_infinity.builder import OmegaInfinityEngine

    out_dir = tmp_path / "omega_infinity_suite"
    manifest = OmegaInfinityEngine().build_everything(output_dir=out_dir)
    assert manifest["status"] == "OMEGA_INFINITY_BUILD_EVERYTHING_COMPLETE"
    assert (out_dir / "index.html").stat().st_size > 15_000
    assert (out_dir / "OMEGA_INFINITY_COMPLETE_INTELLIGENCE_DOSSIER.pdf").read_bytes().startswith(b"%PDF-")
    assert (out_dir / "omega_infinity.db").exists()

    wb_path = out_dir / "OMEGA_INFINITY_CAREER_WEALTH_MODEL.xlsx"
    wb = openpyxl.load_workbook(wb_path, data_only=False)
    assert {"100_Point_Decision_Engine", "Wealth_30Y_Scenarios", "University_ROI_Audit", "Skill_Matrix_Tracker"}.issubset(set(wb.sheetnames))
    formulas = [c.value for ws in wb.worksheets for r in ws.iter_rows() for c in r if isinstance(c.value, str) and c.value.startswith("=")]
    assert len(formulas) >= 60

    con = sqlite3.connect(out_dir / "omega_infinity.db")
    try:
        cnt = con.execute("SELECT COUNT(*) FROM engineering_projects").fetchone()[0]
        assert cnt == 50
    finally:
        con.close()

    md = compile_omega_infinity_prompt(fmt="markdown")
    assert md["version"] == OMEGA_INFINITY_VERSION_TAG
    assert md["byte_count"] >= 650_000
    for marker in (
        "PROJECT OMEGA",
        "Aditya Mehra",
        "Dayananda Sagar University",
        "Forward Deployed Engineer",
        "OMEGA CORE",
        "RISK & AUDIT",
        "PRJ-01",
        "PRJ-12",
        "PRJ-ENG-50",
        "V2,000,000,000.0",
    ):
        assert marker in md["content"], f"Missing marker: {marker}"

    xml_res = compile_omega_infinity_prompt(fmt="xml")
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "project_omega_infinity_master_prompt"
    assert len(root.findall(".//career_role")) == 100
    assert len(root.findall(".//engineering_project")) == 50
    assert len(root.findall(".//department")) == 20

    pack = export_omega_infinity_prompt_pack(prompts_dir=tmp_path / "prompts", root_dir=tmp_path)
    assert pack["markdown_bytes"] >= 650_000
    assert pack["xml_bytes"] >= 500_000
    for fpath in pack["files"]:
        assert Path(fpath).exists()


def test_omega_infinity_api_ui_mcp_and_cli(tmp_path: Path):
    """Verify FastAPI /api/v1/omega-infinity/*, /omega-infinity console, MCP tools & CLI."""
    mcp = OmniverseMCPServer()
    t_names = {t["name"] for t in mcp.list_tools()}
    assert {
        "omega_infinity_reality_audit",
        "omega_infinity_build_everything",
        "omega_infinity_v3b_prompt",
    }.issubset(t_names)
    mcp_res = mcp.call_tool("omega_infinity_reality_audit", {})
    assert mcp_res["truth_profile"]["identity"]["preferred_name"] == "Adi"

    client = TestClient(create_app(), base_url="http://localhost")
    assert client.get("/omega-infinity").status_code == 200
    assert client.get("/api/v1/omega-infinity/truth-audit").status_code == 200
    assert client.get("/api/v1/omega-infinity/careers?limit=100").json()["total"] == 100
    assert client.get("/api/v1/omega-infinity/universities/eligibility").status_code == 200
    assert client.get("/api/v1/omega-infinity/wealth/simulate?monthly_income_inr=90000&monthly_expense_inr=40000").status_code == 200

    b_res = client.post("/api/v1/omega-infinity/build-everything", json={"output_dir": str(tmp_path / "api_omega")})
    assert b_res.status_code == 200 and b_res.json()["status"] == "OMEGA_INFINITY_BUILD_EVERYTHING_COMPLETE"

    proc = subprocess.run(
        [sys.executable, "-u", "-m", "omniverse.cli", "omega-infinity", "--build-everything", "--output-dir", str(tmp_path / "cli_omega"), "--verify"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "OMEGA_INFINITY_BUILD_EVERYTHING_COMPLETE" in proc.stdout
    assert "VERIFIED" in proc.stdout
