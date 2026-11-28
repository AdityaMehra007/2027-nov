"""Red-Green TDD Suite: Engine 7 (OMEGA-GOALS), Live Job Scout, Coach Kill-Switches, /goals UI & Career Pack."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

from omniverse.api.app import create_app
from omniverse.mcp.server import OmniverseMCPServer
from omniverse.omega_atlas.goals_engine import OmegaGoalsEngine
from omniverse.omega_atlas.security import Role, TenantContext


def test_omega_goals_7_tables_job_scout_coach_killswitch_and_career_pack(tmp_path: Path):
    """Verify OMEGA-GOALS horizon tracking, zero-fabrication Job Scout, net worth & Kill-Switch coach."""
    eng = OmegaGoalsEngine(db_path=tmp_path / "omega_goals.db")
    ctx = TenantContext(tenant_id="default", actor_id="adi", role=Role.OPERATOR)

    overview = eng.get_overview(ctx=ctx)
    assert overview["horizons_count"] >= 7
    assert len(overview["pillars"]) == 6
    assert len(overview["skill_matrix"]) >= 8

    # Scout jobs (offline curated or public API adapter) — NEVER fabricates unpublished salary
    scout = eng.scout_jobs(ctx=ctx, mode="offline_curated")
    assert scout["discovered_count"] >= 8
    for job in scout["jobs"]:
        assert 0 <= job["fit_score"] <= 100
        assert job["recommended_cv"] in {"CV-A", "CV-B", "CV-C"}
        assert isinstance(job["published_salary"], str) and len(job["published_salary"]) > 0
    assert any(j["published_salary"] == "Not published" for j in scout["jobs"])
    assert scout["staged_approvals_count"] >= 1

    # Net-worth tracking strictly sets illiquid ESOPs = 0 and includes disclaimer
    nw = eng.record_net_worth(
        ctx=ctx,
        snapshot_month="2026-12-01",
        gross_monthly_inr=100_000.0,
        net_monthly_inr=85_000.0,
        emergency_fund_inr=300_000.0,
        liquid_investments_inr=150_000.0,
        total_debt_inr=0.0,
    )
    assert nw["illiquid_esop_inr"] == 0.0
    assert "no guaranteed" in nw["disclaimer"].lower()

    # Kill-switch trigger detection on weekly KPI log (low unaided coding + 45 apps with 1 callback)
    eng.log_weekly_kpi(
        ctx=ctx,
        week_start="2026-11-30",
        unaided_code_hours=2.0,
        sql_dsa_solved=4,
        github_commits=5,
        precision_outreach_sent=45,
        interviews_completed=1,
        study_gpa_score=9.1,
        savings_rate_pct=20.0,
    )
    coach = eng.run_weekly_coach_review(ctx=ctx)
    assert 0 <= coach["adherence_score"] <= 100
    assert any("VIBE_CODING_DANGER" in a or "CONVERSION" in a or "SAVINGS" in a for a in coach["slippage_alerts"])

    # Export Career & 12-Week Sprint Pack cleanly without fabricated phone/email
    pack = eng.export_career_and_sprint_pack(output_dir=tmp_path / "career_out")
    md_text = Path(pack["markdown_path"]).read_text(encoding="utf-8")
    for needle in ("CV-A", "CV-B", "CV-C", "Sarvam AI", "Hawky.ai", "Lyric", "[VERIFY"):
        assert needle in md_text


def test_omega_goals_api_ui_mcp_and_cli():
    """Verify /goals Obsidian UI, /api/v1/atlas/goals/*, MCP tools & CLI --goals."""
    mcp = OmniverseMCPServer()
    names = {t["name"] for t in mcp.list_tools()}
    assert {"omega_goals_overview", "omega_goals_scout_jobs", "omega_goals_weekly_review"}.issubset(names)

    ov = mcp.call_tool("omega_goals_overview", {})
    assert ov["horizons_count"] >= 7

    client = TestClient(create_app(), base_url="http://localhost")
    assert client.get("/goals").status_code == 200
    assert client.get("/api/v1/atlas/goals/overview").status_code == 200

    denied = client.post("/api/v1/atlas/goals/scout", json={"role": "VIEWER"})
    assert denied.status_code == 403

    scout_res = client.post("/api/v1/atlas/goals/scout", json={"role": "ADMIN"})
    assert scout_res.status_code == 200 and scout_res.json()["discovered_count"] >= 8

    proc = subprocess.run(
        [sys.executable, "-u", "-m", "omniverse.cli", "omega-atlas", "--goals", "--verify"],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "OMEGA-GOALS" in proc.stdout
