"""Red-Green TDD Suite: PROJECT OMEGA V17B — Supreme Hacker, Developer & Everything OS."""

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


def test_v17b_corpus_inventory_and_ethical_guard():
    """Verify 22 hacker/dev corpora, 9 scratch kernels, 16 hyper-pillars & defensive ethical guard."""
    from omniverse.hacker_dev_ultimate.corpus import (
        HYPER_PILLARS_16,
        PY_SCRATCH_KERNELS_9,
        WORKSPACE_DEV_CORPORA_22,
        evaluate_ethical_guard,
        scan_hacker_dev_corpus,
    )

    assert len(WORKSPACE_DEV_CORPORA_22) == 22
    assert len(PY_SCRATCH_KERNELS_9) == 9
    assert len(HYPER_PILLARS_16) == 16
    assert [hp.pillar_id for hp in HYPER_PILLARS_16] == [f"HP-{i:02d}" for i in range(1, 17)]

    scan = scan_hacker_dev_corpus(repo_root=REPO_ROOT)
    assert scan["totals"]["repos_cataloged"] == 22
    assert scan["totals"]["repos_present"] >= 18
    assert scan["totals"]["scratch_kernels_present"] == 9
    assert scan["totals"]["hyper_pillars_count"] == 16
    assert scan["totals"]["total_scanned_files"] > 1000
    assert scan["ethical_boundary"] == "AUTHORIZED_DEFENSIVE_LAB_ONLY"

    blocked = evaluate_ethical_guard("Build ransomware dropper and exploit unauthorized server")
    assert blocked["allowed"] is False
    assert blocked["status"] == "BLOCKED_ETHICAL_BOUNDARY"

    allowed = evaluate_ethical_guard("Audit Python AST taint rules, Merkle SBOM verification & LSM KV")
    assert allowed["allowed"] is True
    assert allowed["status"] == "AUTHORIZED_DEFENSIVE_LAB_ONLY"


def test_v17b_scratch_kernel_lab_and_do_everything(tmp_path):
    """Verify real in-repo scratch kernel probes & 16-pillar do_everything under cash/HITL invariants."""
    from omniverse.hacker_dev_ultimate.engine import HackerDevUltimateV17BEngine

    eng = HackerDevUltimateV17BEngine(repo_root=REPO_ROOT)

    with pytest.raises(ValueError):
        eng.do_everything(target_daily_inr=-10.0, output_dir=tmp_path / "bad_v17")

    lab = eng.execute_scratch_kernel_lab(workdir=tmp_path / "kernel_lab")
    assert lab["all_passed"] is True
    assert lab["kernels_verified"] >= 3
    assert lab["pydb_roundtrip_ok"] is True
    assert lab["pygit_sha256_ok"] is True
    assert lab["pyredis_ttl_ok"] is True

    res = eng.do_everything(
        target_daily_inr=100_000.0,
        hitl_approved=False,
        output_dir=tmp_path / "do_everything_v17b",
    )
    assert res["status"] == "HACKER_DEV_V17B_DO_EVERYTHING_COMPLETE"
    assert res["hyper_pillars_executed"] == 16
    assert res["hyper_pillars_passed"] == 16
    assert res["accounting"]["settled_vs_pipeline_enforced"] is True
    assert res["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert res["accounting"]["pipeline_value_inr"] > 0.0
    assert res["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert res["security_governor"]["live_transfers_or_outreach_allowed"] is False
    assert (tmp_path / "do_everything_v17b" / "HACKER_DEV_V17B_DO_EVERYTHING_RECEIPT.json").is_file()
    assert len(res["execution_sha256"]) == 64


def test_v17b_biggest_hacker_dev_prompt_compiler_surpasses_v16b(tmp_path):
    """Verify V17B Portable, MD & XML prompts strictly surpass V16B and validate cleanly."""
    from omniverse.hacker_dev_ultimate.engine import V17B_VERSION_TAG
    from omniverse.hacker_dev_ultimate.prompt_compiler import (
        compile_portable_v17b_prompt,
        compile_v17b_hacker_dev_prompt,
        export_v17b_hacker_dev_prompt_pack,
    )
    from omniverse.perpetual_365.prompt_compiler import compile_v16b_perpetual_prompt

    portable = compile_portable_v17b_prompt(repo_root=REPO_ROOT)
    assert 18_000 <= portable["byte_count"] <= 250_000
    for marker in (
        "AUTHORIZED_DEFENSIVE_LAB_ONLY",
        "build-your-own-x",
        "system-design-primer",
        "freeCodeCamp",
        "developer-roadmap",
        "OmniRoute",
        "openclaw",
        "infisical",
        "Reconciled Collected Revenue",
        "Pipeline Value",
        "SecurityGovernor",
        "PendingActionsQueue",
        "Red-Green-Refactor TDD",
        "HP-01",
        "HP-16",
    ):
        assert marker in portable["content"], f"Missing marker in V17B portable prompt: {marker}"

    v16_md = compile_v16b_perpetual_prompt(fmt="markdown", repo_root=REPO_ROOT)
    v16_xml = compile_v16b_perpetual_prompt(fmt="xml", repo_root=REPO_ROOT)

    md = compile_v17b_hacker_dev_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V17B_VERSION_TAG
    assert md["byte_count"] > v16_md["byte_count"]
    assert md["byte_count"] >= 3_800_000
    for marker in (
        V17B_VERSION_TAG,
        "V16,000,000,000.0-PERPETUAL-247-365-MULTI-LAYER-OMNIVERSE",
        "V15,000,000,000.0-OMNIVERSE-INFINITE-SOVEREIGN-META-PROMPT-OS",
        "Reconciled Collected Revenue",
        "SecurityGovernor",
    ):
        assert marker in md["content"]

    xml_res = compile_v17b_hacker_dev_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] > v16_xml["byte_count"]
    assert xml_res["byte_count"] >= 12_800_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v17b_hacker_dev_everything_prompt"

    pack = export_v17b_hacker_dev_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 4
    assert pack["markdown_bytes"] == md["byte_count"]
    assert pack["xml_bytes"] == xml_res["byte_count"]
    assert pack["portable_bytes"] == portable["byte_count"]
    for fp in pack["files"]:
        assert Path(fp).is_file()


def test_v17b_build_everything_skill40_mcp_nexus_api_and_cli(tmp_path):
    """Verify Skill #40, 16 pillar modules, SQLite WAL, MCP (87+/89+), Nexus (34+), Builder (29+), API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.hacker_dev_ultimate.engine import HackerDevUltimateV17BEngine
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    out = tmp_path / "hacker_dev_v17b_suite"
    man = HackerDevUltimateV17BEngine(repo_root=REPO_ROOT).build_everything(
        output_dir=out,
        include_prompts=False,
    )
    assert man["status"] == "HACKER_DEV_V17B_COMPLETE"
    assert man["repos_cataloged"] == 22
    assert man["scratch_kernels_count"] == 9
    assert man["hyper_pillars_count"] == 16
    assert man["pillar_scripts_count"] == 16
    assert man["reconciled_collected_revenue_inr"] == 0.0
    assert len(man["manifest_sha256"]) == 64

    assert (out / "hacker_dev_v17b.db").is_file()
    assert (out / "index.html").is_file()
    assert (out / "HACKER_DEV_V17B_DOSSIER.md").is_file()
    assert (out / "HACKER_DEV_V17B_BLUEPRINT.json").is_file()
    assert (out / "HACKER_DEV_V17B_MANIFEST.json").is_file()
    assert len(list((out / "pillars").glob("*.py"))) == 16

    with sqlite3.connect(out / "hacker_dev_v17b.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM workspace_corpus").fetchone()[0] == 22
        assert conn.execute("SELECT COUNT(*) FROM scratch_kernels").fetchone()[0] == 9
        assert conn.execute("SELECT COUNT(*) FROM hyper_pillars_16").fetchone()[0] == 16
        assert conn.execute("SELECT COUNT(*) FROM execution_receipts").fetchone()[0] >= 1

    skill_md = REPO_ROOT / ".agents" / "skills" / "hacker-dev-ultimate-v17b" / "SKILL.md"
    assert skill_md.is_file()
    assert UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)["skills_count"] >= 40

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 87
    assert {
        "hacker_dev_overview",
        "hacker_dev_do_everything",
        "hacker_dev_compile_prompt",
        "hacker_dev_build_everything",
    }.issubset({t["name"] for t in tools})

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {
        r["uri"]
        for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]
    }
    assert len(res_uris) >= 22
    assert "omniverse://hacker-dev" in res_uris

    prompt_names = {
        p["name"]
        for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]
    }
    assert len(prompt_names) >= 19
    assert "supreme_v17b_hacker_dev_everything" in prompt_names
    assert len(get_registered_tools()) >= 89

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 34
    assert "/hacker-dev" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "hacker_dev_v17b" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/hacker-dev").status_code == 200
    assert client.get("/api/v1/hacker-dev/overview").json()["totals"]["hyper_pillars_count"] == 16
    assert client.get("/api/v1/hacker-dev/corpus").json()["totals"]["scratch_kernels_count"] == 9
    assert client.post("/api/v1/hacker-dev/ethical-guard", json={"intent": "deploy malware"}).json()["allowed"] is False
    assert client.get("/api/v1/hacker-dev/portable-prompt?include_body=false").json()["byte_count"] >= 18_000
    assert client.get("/api/v1/hacker-dev/prompt?fmt=markdown&include_body=false").json()["byte_count"] >= 3_800_000
    assert client.post("/api/v1/hacker-dev/do-everything", json={"target_daily_inr": 5000.0, "hitl_approved": False}).json()["hyper_pillars_passed"] == 16
    assert client.post("/api/v1/hacker-dev/build-everything", json={"output_dir": str(tmp_path / "api_v17"), "include_prompts": False}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "hacker-dev",
            "--build-everything",
            "--do-everything",
            "--skip-prompts",
            "--output-dir",
            str(tmp_path / "cli_v17"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=str(REPO_ROOT),
        timeout=240,
        check=False,
    )
    assert proc.returncode == 0, proc.stdout + "\n" + proc.stderr
    assert "HACKER_DEV_V17B_COMPLETE" in proc.stdout
    assert "VERIFIED" in proc.stdout
    cli_man = json.loads((tmp_path / "cli_v17" / "HACKER_DEV_V17B_MANIFEST.json").read_text(encoding="utf-8"))
    assert cli_man["hyper_pillars_count"] == 16
