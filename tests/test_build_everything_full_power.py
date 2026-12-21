# Copyright 2026 CASHFLOW INFINITY: OMNIVERSE
# Apache License, Version 2.0

"""Red-Green-Refactor verification suite for unified ecosystem bridges, sibling cores, and Infisical wiring."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def test_ecosystem_bridges_and_cores_stage_listed_and_executes_hermetically(tmp_path: Path) -> None:
    """Verify the unified BuildEverything stage exercises all bridges, sibling cores, Omnia packages, and skills."""
    from omniverse.build_everything import _STAGE_CATALOG, BuildEverythingOrchestrator

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    stage_ids = [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]
    assert "ecosystem_bridges_and_cores" in stage_ids

    spec = next(s for s in _STAGE_CATALOG if s.stage_id == "ecosystem_bridges_and_cores")
    stage_exec = orch._execute_stage(
        spec,
        suite_root=tmp_path,
        include_prompts=False,
        accounting={},
    )
    assert stage_exec["id"] == "ecosystem_bridges_and_cores"
    assert stage_exec["sha256"]

    res = orch._build_ecosystem_bridges_and_cores(tmp_path)
    assert res["bridges_verified"] == 4
    assert res["sibling_cores_verified"] == 4
    assert res["omnia_packages_verified"] == 2
    assert res["skill_runners_discovered"] >= 21
    assert res["skill_runners_compiled"] == res["skill_runners_discovered"]
    assert res["infisical_hitl_gate_status"] == "GATED_PENDING_APPROVAL"
    assert res["env_hygiene_total_keys"] >= 10
    assert res["omniroute_endpoints_count"] >= 7
    assert res["omniroute_compression_saved_chars"] > 0
    assert Path(str(res["receipt_path"])).is_file()
    receipt = json.loads(Path(str(res["receipt_path"])).read_text(encoding="utf-8"))
    assert receipt["stage"] == "ecosystem_bridges_and_cores"


def test_infisical_vault_hygiene_and_hitl_governance() -> None:
    """Verify Infisical secret hygiene audit redacts values and gates production mutations."""
    from omniverse.core.secrets import (
        InfisicalClient,
        InfisicalConfig,
        OmniverseSecretVault,
    )

    vault = OmniverseSecretVault(client=InfisicalClient(InfisicalConfig(timeout_sec=0.3)))
    hygiene = vault.audit_env_hygiene(REPO_ROOT / ".env.example", REPO_ROOT / ".env")
    assert hygiene["total_keys"] >= 10
    for item in hygiene["keys"]:
        assert item["redacted_value"] in {"[REDACTED]", "[EMPTY]"}

    gated = vault.mutate_secret_governed(
        operation="set",
        secret_name="LIVE_EXCHANGE_KEY",
        secret_value="test_secret_material_never_applied",
        environment="production",
    )
    assert gated["status"] == "GATED_PENDING_APPROVAL"


def test_fastapi_openapi_includes_latest_crowns_and_infisical_routes() -> None:
    """Verify live FastAPI app mounts V17B, V18B, and Infisical paths ready for OpenAPI export."""
    from omniverse.api.app import create_app

    app = create_app()
    paths = set(app.openapi()["paths"].keys())
    assert len(paths) > 323
    assert any(p.startswith("/api/v1/infisical") for p in paths)
    assert any(p.startswith("/api/v1/hacker-dev") for p in paths)
    assert any(p.startswith("/api/v1/investments") for p in paths)

    client = TestClient(app)
    resp = client.get("/api/v1/infisical/audit-env")
    assert resp.status_code == 200
    assert resp.json()["total_keys"] >= 10
    ui_resp = client.get("/infisical")
    assert ui_resp.status_code == 200


def test_v22b_v23b_and_public_apis_stages_execute_hermetically(tmp_path: Path) -> None:
    """Verify V22B, V23B, and public_apis_catalog stages are registered and run hermetically."""
    from omniverse.build_everything import _STAGE_CATALOG, BuildEverythingOrchestrator

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    stage_ids = [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]
    for expected in ("persistent_agents_v23b", "agent_startup_v22b", "public_apis_catalog"):
        assert expected in stage_ids
        spec = next(s for s in _STAGE_CATALOG if s.stage_id == expected)
        stage_exec = orch._execute_stage(
            spec,
            suite_root=tmp_path,
            include_prompts=False,
            accounting={},
        )
        assert stage_exec["id"] == expected
        assert stage_exec["sha256"]
