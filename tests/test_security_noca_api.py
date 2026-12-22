"""Tests for Windows DPAPI vault backend and FastAPI NOCA security routes."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from omniverse.api.routes.security_noca import get_security_noca_router
from omniverse.security import (
    CredentialError,
    CredentialStore,
    DpapiVaultBackend,
    is_valid_reference,
)


def test_dpapi_vault_roundtrip_or_fails_closed(tmp_path: Path) -> None:
    backend = DpapiVaultBackend(tmp_path / "dpapi")
    store = CredentialStore(tmp_path / "vault", backend=backend)
    store.configure("dpapi")

    if sys.platform != "win32":
        with pytest.raises(CredentialError, match="credential_backend_unsupported"):
            store.doctor()
        return

    assert store.doctor()["status"] == "ok"
    secret = "sk-windows-dpapi-secret-value"
    ref = store.store("router_api_key", "prod-nim", secret)
    assert is_valid_reference(ref)

    # Confirm ciphertext on disk does NOT contain plaintext secret bytes.
    dpapi_files = list((tmp_path / "dpapi").glob("*.dpapi"))
    assert len(dpapi_files) == 1
    raw_disk = dpapi_files[0].read_bytes()
    assert secret.encode("utf-8") not in raw_disk

    assert store.resolve(ref).decode("utf-8") == secret
    store.retire(ref)
    assert not dpapi_files[0].exists()


def test_security_noca_fastapi_routes() -> None:
    app = FastAPI()
    app.include_router(get_security_noca_router(), prefix="/api/v1")
    client = TestClient(app)

    h = client.get("/api/v1/security/health")
    assert h.status_code == 200
    assert h.json()["reference_schema"] == "ocu1"
    assert h.json()["guardrails_mode"] == "fail-closed"

    good_ref = "ocu1:" + "a" * 32 + ":api_key:" + "b" * 64 + ":" + "c" * 32
    r_ok = client.post("/api/v1/security/credentials/validate-reference", json={"reference": good_ref})
    assert r_ok.status_code == 200
    assert r_ok.json()["valid"] is True

    r_bad = client.post(
        "/api/v1/security/credentials/validate-reference", json={"reference": "sk-plaintext"}
    )
    assert r_bad.status_code == 200
    assert r_bad.json()["valid"] is False

    # Loop prevention rejects self-referential endpoint
    ep_bad = client.post(
        "/api/v1/security/guardrails/validate-endpoint",
        json={
            "guardrails_url": "http://127.0.0.1:8090",
            "router_url": "http://host.openshell.internal:8090/v1",
        },
    )
    assert ep_bad.status_code == 400
    assert ep_bad.json()["valid"] is False

    ep_ok = client.post(
        "/api/v1/security/guardrails/validate-endpoint",
        json={
            "guardrails_url": "https://integrate.api.nvidia.com/v1",
            "router_url": "http://host.openshell.internal:8090/v1",
        },
    )
    assert ep_ok.status_code == 200
    assert ep_ok.json()["valid"] is True

    # Disabled preflight allows through cleanly
    pre = client.post(
        "/api/v1/security/guardrails/preflight",
        json={
            "enabled": False,
            "payload": {"messages": [{"role": "user", "content": "hi"}]},
        },
    )
    assert pre.status_code == 200
    assert pre.json()["allowed"] is True
    assert pre.json()["verdict"] == "disabled"
