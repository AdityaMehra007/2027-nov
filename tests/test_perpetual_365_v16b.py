"""Red-Green TDD Suite: PROJECT OMEGA V16B — 24/7/365 Perpetual Non-Stop Multi-Layer OS."""

from __future__ import annotations

import json
import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_perpetual_12_layers_and_7_cadence_catalog():
    """Verify 12 sovereign architecture layers (L00..L11), 7 24/7/365 cadences & 4 infra templates."""
    from omniverse.perpetual_365.layers import (
        CADENCE_SCHEDULE_24_7_365,
        INFRA_TEMPLATES_247,
        PERPETUAL_LAYERS_12,
        get_perpetual_architecture_catalog,
    )

    assert len(PERPETUAL_LAYERS_12) == 12
    assert [layer.layer_id for layer in PERPETUAL_LAYERS_12] == [f"L{i:02d}" for i in range(12)]
    assert len(CADENCE_SCHEDULE_24_7_365) == 7
    assert {c.cadence_id for c in CADENCE_SCHEDULE_24_7_365} == {
        "EVERY_60S",
        "EVERY_5M",
        "HOURLY",
        "DAILY_365",
        "WEEKLY_52",
        "QUARTERLY_4",
        "ANNUAL_365",
    }
    assert len(INFRA_TEMPLATES_247) == 4

    cat = get_perpetual_architecture_catalog()
    assert cat["totals"]["layers_count"] == 12
    assert cat["totals"]["cadences_count"] == 7
    assert cat["totals"]["infra_templates_count"] == 4
    assert cat["totals"]["zero_speculative_guarantees"] is True


def test_perpetual_tick_circuit_breaker_dlq_and_365_day_endurance(tmp_path):
    """Verify WAL tick persistence, fault recovery, 365-day simulation, continuous daemon bounds & cash/HITL invariants."""
    from omniverse.perpetual_365.engine import Perpetual365Engine

    eng = Perpetual365Engine(repo_root=REPO_ROOT)

    with pytest.raises(ValueError):
        eng.simulate_365_day_endurance(days=0, db_path=tmp_path / "bad.db")

    db_tick = tmp_path / "tick.db"
    tick = eng.run_tick(db_path=db_tick, hitl_approved=False, force_fault_test=True)
    assert tick["status"] == "TICK_COMPLETED"
    assert tick["resilience"]["fault_injected"] is True
    assert tick["resilience"]["circuit_breaker_recovered"] is True
    assert tick["resilience"]["dlq_unresolved"] == 0
    assert tick["accounting"]["settled_vs_pipeline_enforced"] is True
    assert tick["accounting"]["real_settled_revenue_inr"] == 0.0
    assert tick["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert tick["security_governor"]["live_transfers_or_outreach_allowed"] is False

    db_365 = tmp_path / "endurance_365.db"
    sim = eng.simulate_365_day_endurance(days=365, db_path=db_365, hitl_approved=False)
    assert sim["days_simulated"] == 365
    assert sim["daily_runs"] == 365
    assert sim["weekly_eval_runs"] >= 52
    assert sim["quarterly_tax_lut_audits"] == 4
    assert sim["annual_compactions"] == 1
    assert sim["dlq_unresolved"] == 0
    assert sim["hash_chain_intact"] is True
    assert sim["accounting"]["real_settled_revenue_inr"] == 0.0
    assert sim["security_governor"]["status"] == "GATED_PENDING_APPROVAL"

    daemon_res = eng.run_continuous_daemon(
        interval_seconds=0.0,
        max_cycles=3,
        db_path=tmp_path / "daemon.db",
        hitl_approved=False,
    )
    assert daemon_res["cycles_completed"] == 3
    assert daemon_res["dlq_unresolved"] == 0
    assert daemon_res["accounting"]["real_settled_revenue_inr"] == 0.0


def test_perpetual_build_everything_layers_infra_html_and_v16b_prompts(tmp_path):
    """Materialize 12 layer scripts, 4 infra configs, WAL SQLite DB, HTML War Room & V16B > V15B prompts."""
    from omniverse.perpetual_365.engine import V16B_VERSION_TAG, Perpetual365Engine
    from omniverse.perpetual_365.prompt_compiler import (
        compile_portable_v16b_perpetual_prompt,
        compile_v16b_perpetual_prompt,
        export_v16b_perpetual_prompt_pack,
    )
    from omniverse.supreme_meta_v15b.prompt_compiler import (
        compile_v15b_supreme_meta_prompt,
    )

    out = tmp_path / "perpetual_365_suite"
    man = Perpetual365Engine(repo_root=REPO_ROOT).build_everything(output_dir=out)

    assert man["status"] == "PERPETUAL_365_V16B_COMPLETE"
    assert man["layers_count"] == 12
    assert man["cadences_count"] == 7
    assert man["layer_scripts_count"] == 12
    assert man["infra_manifests_count"] == 4
    assert man["endurance_days_verified"] == 365
    assert man["real_settled_revenue_inr"] == 0.0
    assert len(man["manifest_sha256"]) == 64

    assert (out / "perpetual_state.db").is_file()
    assert (out / "index.html").is_file()
    assert (out / "PERPETUAL_365_BLUEPRINT.json").is_file()
    assert (out / "PERPETUAL_365_DOSSIER.md").is_file()
    assert (out / "PERPETUAL_365_MANIFEST.json").is_file()
    assert len(list((out / "layers").glob("*.py"))) == 12
    assert (out / "infra" / "docker-compose.perpetual.yml").is_file()
    assert (out / "infra" / "omniverse-perpetual.service").is_file()
    assert (out / "infra" / "watchdog_24_7_365.ps1").is_file()
    assert (out / "infra" / "k8s-perpetual-daemon.yaml").is_file()

    with sqlite3.connect(out / "perpetual_state.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM layers_12").fetchone()[0] == 12
        assert conn.execute("SELECT COUNT(*) FROM cadences_7").fetchone()[0] == 7
        assert conn.execute("SELECT COUNT(*) FROM perpetual_ticks").fetchone()[0] >= 365

    portable = compile_portable_v16b_perpetual_prompt(repo_root=REPO_ROOT)
    assert 14_000 <= portable["byte_count"] <= 180_000
    for marker in ("SecurityGovernor", "Reconciled Collected Revenue", "L00", "L11", "365"):
        assert marker in portable["content"]

    v15_md = compile_v15b_supreme_meta_prompt(fmt="markdown", repo_root=REPO_ROOT)
    v15_xml = compile_v15b_supreme_meta_prompt(fmt="xml", repo_root=REPO_ROOT)

    md = compile_v16b_perpetual_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V16B_VERSION_TAG
    assert md["byte_count"] > v15_md["byte_count"]
    assert md["byte_count"] >= 3_350_000
    for marker in (
        V16B_VERSION_TAG,
        "V15,000,000,000.0-OMNIVERSE-INFINITE-SOVEREIGN-META-PROMPT-OS",
        "V14,000,000,000.0-GLOBAL-INCOMES-OUTCOMES-DAILY-TREASURY-OMNIVERSE",
        "Reconciled Collected Revenue",
        "SecurityGovernor",
    ):
        assert marker in md["content"]

    xml_res = compile_v16b_perpetual_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] > v15_xml["byte_count"]
    assert xml_res["byte_count"] >= 11_300_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v16b_perpetual_prompt"

    pack = export_v16b_perpetual_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 4
    for fp in pack["files"]:
        assert Path(fp).is_file()


def test_v16b_skill39_mcp_nexus_builder_api_and_cli(tmp_path):
    """Verify Skill #39, MCP (83/85 tools, 21 resources, 18 prompts), Nexus 33 consoles, 28-stage Builder, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    skill_md = REPO_ROOT / ".agents" / "skills" / "perpetual-365-layers" / "SKILL.md"
    assert skill_md.is_file()
    assert UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)["skills_count"] >= 39

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 83
    assert {
        "perpetual_ops_overview",
        "perpetual_ops_run_tick",
        "perpetual_ops_simulate_365",
        "perpetual_ops_build_everything",
    }.issubset({t["name"] for t in tools})

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {
        r["uri"]
        for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]
    }
    assert len(res_uris) >= 21
    assert "omniverse://perpetual-ops" in res_uris

    prompt_names = {
        p["name"]
        for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]
    }
    assert len(prompt_names) >= 18
    assert "supreme_v16b_perpetual_365" in prompt_names
    assert len(get_registered_tools()) >= 85

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 33
    assert "/perpetual-ops" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "perpetual_365_v16b" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/perpetual-ops").status_code == 200
    assert client.get("/api/v1/perpetual-ops/overview").json()["totals"]["layers_count"] == 12
    assert client.get("/api/v1/perpetual-ops/tick").json()["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert client.post("/api/v1/perpetual-ops/simulate-365", json={"days": 365, "hitl_approved": False}).json()["days_simulated"] == 365
    assert client.get("/api/v1/perpetual-ops/portable-prompt?include_body=false").json()["byte_count"] >= 14_000
    assert client.get("/api/v1/perpetual-ops/prompt?fmt=markdown&include_body=false").json()["byte_count"] >= 3_350_000
    assert client.post("/api/v1/perpetual-ops/build-everything", json={"output_dir": str(tmp_path / "api_v16")}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "perpetual-ops",
            "--build-everything",
            "--simulate-365",
            "--output-dir",
            str(tmp_path / "cli_v16"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=str(REPO_ROOT),
        timeout=120,
        check=False,
    )
    assert proc.returncode == 0, proc.stdout + "\n" + proc.stderr
    assert "PERPETUAL_365_V16B_COMPLETE" in proc.stdout
    assert "VERIFIED" in proc.stdout
    man = json.loads((tmp_path / "cli_v16" / "PERPETUAL_365_MANIFEST.json").read_text(encoding="utf-8"))
    assert man["layers_count"] == 12
    assert man["endurance_days_verified"] == 365
