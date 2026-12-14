"""Red-Green TDD Suite: Infisical Repository, Self-Hosted Stack, Client, Governance & API."""

from __future__ import annotations

import json
import subprocess
import sys
import threading
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import yaml
from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


class _MockInfisicalState:
    def __init__(self) -> None:
        self.client_id = "ua_client_123"
        self.client_secret = "ua_secret_456"
        self.issued_token = "tok_infisical_mock_abc"
        self.secrets: dict[str, dict[str, Any]] = {
            "STRIPE_WEBHOOK_SECRET": {
                "secretKey": "STRIPE_WEBHOOK_SECRET",
                "secretValue": "whsec_live_super_secret_value",
                "environment": "dev",
                "secretPath": "/",
                "version": 1,
            },
            "RAZORPAY_KEY_SECRET": {
                "secretKey": "RAZORPAY_KEY_SECRET",
                "secretValue": "rzp_live_super_secret_value",
                "environment": "dev",
                "secretPath": "/",
                "version": 1,
            },
        }


def _start_mock_infisical_server() -> tuple[ThreadingHTTPServer, _MockInfisicalState, str]:
    state = _MockInfisicalState()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:
            return

        def _send_json(self, code: int, payload: dict[str, Any]) -> None:
            raw = json.dumps(payload).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def _read_json(self) -> dict[str, Any]:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length > 0 else b"{}"
            return json.loads(raw.decode("utf-8"))

        def _authorized(self) -> bool:
            return self.headers.get("Authorization") == f"Bearer {state.issued_token}"

        def do_GET(self) -> None:
            parsed = urllib.parse.urlparse(self.path)
            if parsed.path == "/api/status":
                self._send_json(200, {"date": "2026-12-14T00:00:00Z", "message": "Ok"})
                return
            if not self._authorized():
                self._send_json(401, {"message": "Unauthorized"})
                return
            if parsed.path == "/api/v3/secrets/raw":
                self._send_json(200, {"secrets": list(state.secrets.values())})
                return
            if parsed.path.startswith("/api/v3/secrets/raw/"):
                name = urllib.parse.unquote(parsed.path.rsplit("/", 1)[-1])
                if name not in state.secrets:
                    self._send_json(404, {"message": "Secret not found"})
                    return
                self._send_json(200, {"secret": state.secrets[name]})
                return
            self._send_json(404, {"message": "Not found"})

        def do_POST(self) -> None:
            parsed = urllib.parse.urlparse(self.path)
            body = self._read_json()
            if parsed.path == "/api/v1/auth/universal-auth/login":
                if body.get("clientId") == state.client_id and body.get("clientSecret") == state.client_secret:
                    self._send_json(
                        200,
                        {
                            "accessToken": state.issued_token,
                            "expiresIn": 7200,
                            "accessTokenMaxTTL": 43200,
                            "tokenType": "Bearer",
                        },
                    )
                    return
                self._send_json(401, {"message": "Invalid credentials"})
                return
            if not self._authorized():
                self._send_json(401, {"message": "Unauthorized"})
                return
            if parsed.path.startswith("/api/v3/secrets/raw/"):
                name = urllib.parse.unquote(parsed.path.rsplit("/", 1)[-1])
                rec = {
                    "secretKey": name,
                    "secretValue": body.get("secretValue", ""),
                    "environment": body.get("environment", "dev"),
                    "secretPath": body.get("secretPath", "/"),
                    "version": 1,
                }
                state.secrets[name] = rec
                self._send_json(200, {"secret": rec})
                return
            self._send_json(404, {"message": "Not found"})

        def do_PATCH(self) -> None:
            parsed = urllib.parse.urlparse(self.path)
            if not self._authorized():
                self._send_json(401, {"message": "Unauthorized"})
                return
            if parsed.path.startswith("/api/v3/secrets/raw/"):
                name = urllib.parse.unquote(parsed.path.rsplit("/", 1)[-1])
                if name not in state.secrets:
                    self._send_json(404, {"message": "Secret not found"})
                    return
                body = self._read_json()
                state.secrets[name]["secretValue"] = body.get("secretValue", "")
                state.secrets[name]["version"] += 1
                self._send_json(200, {"secret": state.secrets[name]})
                return
            self._send_json(404, {"message": "Not found"})

        def do_DELETE(self) -> None:
            parsed = urllib.parse.urlparse(self.path)
            if not self._authorized():
                self._send_json(401, {"message": "Unauthorized"})
                return
            if parsed.path.startswith("/api/v3/secrets/raw/"):
                name = urllib.parse.unquote(parsed.path.rsplit("/", 1)[-1])
                removed = state.secrets.pop(name, None)
                if not removed:
                    self._send_json(404, {"message": "Secret not found"})
                    return
                self._send_json(200, {"secret": removed})
                return
            self._send_json(404, {"message": "Not found"})

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address
    return server, state, f"http://{host}:{port}"


def test_cloned_infisical_repo_and_gitignore():
    """Verify Infisical/infisical.git is cloned locally and ignored in parent .gitignore."""
    inf_dir = REPO_ROOT / "infisical"
    assert inf_dir.is_dir()
    assert (inf_dir / "docker-compose.prod.yml").is_file()
    assert (inf_dir / "backend").is_dir()
    assert (inf_dir / "frontend").is_dir()

    gitignore = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
    assert "infisical/" in gitignore


def test_selfhosted_launcher_infisical_stack(tmp_path):
    """Verify selfhosted_launcher registers infisical and emits valid Docker Compose + .env."""
    sys.path.insert(0, str(REPO_ROOT))
    from scripts.selfhosted_launcher import STACKS, generate_stack

    assert "infisical" in STACKS
    doc = yaml.safe_load(STACKS["infisical"]["compose"])
    assert set(doc["services"].keys()) == {"db", "redis", "backend"}
    assert doc["services"]["backend"]["image"] == "infisical/infisical:latest"

    out_dir = tmp_path / "infisical_stack"
    generate_stack("infisical", out_dir, domain="vault.omniverse.local", with_caddy=True)
    assert (out_dir / "docker-compose.yml").is_file()
    assert (out_dir / ".env").is_file()
    assert (out_dir / "Caddyfile").is_file()

    env_text = (out_dir / ".env").read_text(encoding="utf-8")
    assert "ENCRYPTION_KEY=" in env_text
    assert "AUTH_SECRET=" in env_text
    assert "POSTGRES_PASSWORD=" in env_text


def test_infisical_client_vault_hitl_and_settings_hydration():
    """Verify Universal Auth, Secret CRUD, redaction, SecurityGovernor HITL gate & settings hydration."""
    from omniverse.core.config import OmniverseSettings
    from omniverse.core.secrets import (
        InfisicalClient,
        InfisicalConfig,
        OmniverseSecretVault,
    )
    from omniverse.core.security import SecurityGovernor

    server, state, base_url = _start_mock_infisical_server()
    try:
        cfg = InfisicalConfig(
            site_url=base_url,
            client_id=state.client_id,
            client_secret=state.client_secret,
            project_slug="omniverse",
            environment="dev",
        )
        client = InfisicalClient(cfg)
        assert client.check_status()["online"] is True

        # Redacted listing must never leak plaintext secret values
        gov = SecurityGovernor(strict_mode=True)
        vault = OmniverseSecretVault(client=client, governor=gov)
        redacted = vault.list_redacted_secrets()
        assert len(redacted) == 2
        assert all(item["value"] == "[REDACTED]" for item in redacted)
        assert "whsec_live_super_secret_value" not in json.dumps(redacted)

        # Production secret mutation must be gated by SecurityGovernor HITL
        gated = vault.mutate_secret_governed(
            operation="set",
            secret_name="NEW_PROD_KEY",
            secret_value="super_sensitive_prod_token",
            environment="prod",
        )
        assert gated["status"] == "GATED_PENDING_APPROVAL"
        assert "NEW_PROD_KEY" not in state.secrets
        req_id = gated["request_id"]
        assert "super_sensitive_prod_token" not in json.dumps(gov.get_audit_records())

        # Grant HITL approval and apply
        assert gov.grant_approval(req_id, approver="chief_security_officer") is True
        applied = vault.mutate_secret_governed(
            operation="set",
            secret_name="NEW_PROD_KEY",
            secret_value="super_sensitive_prod_token",
            environment="prod",
            approval_req_id=req_id,
        )
        assert applied["status"] == "MUTATION_APPLIED"
        assert applied["value"] == "[REDACTED]"
        assert state.secrets["NEW_PROD_KEY"]["secretValue"] == "super_sensitive_prod_token"

        # Hydrate OmniverseSettings from Infisical
        settings = OmniverseSettings()
        res = settings.hydrate_from_infisical(client=client)
        assert res["hydrated"] is True
        assert "STRIPE_WEBHOOK_SECRET" in res["updated_keys"]
        assert settings.stripe_webhook_secret == "whsec_live_super_secret_value"
        assert settings.razorpay_key_secret == "rzp_live_super_secret_value"

        # Delete requires HITL even in dev
        del_gated = vault.mutate_secret_governed(operation="delete", secret_name="NEW_PROD_KEY", environment="dev")
        assert del_gated["status"] == "GATED_PENDING_APPROVAL"
        assert gov.grant_approval(del_gated["request_id"]) is True
        del_done = vault.mutate_secret_governed(
            operation="delete",
            secret_name="NEW_PROD_KEY",
            environment="dev",
            approval_req_id=del_gated["request_id"],
        )
        assert del_done["status"] == "MUTATION_APPLIED"
        assert "NEW_PROD_KEY" not in state.secrets
    finally:
        server.shutdown()
        server.server_close()


def test_infisical_api_routes_console_and_bridge_cli():
    """Verify FastAPI /api/v1/infisical/*, /infisical HTML console, and infisical_bridge CLI."""
    from omniverse.api.app import create_app

    client = TestClient(create_app())

    html_resp = client.get("/infisical")
    assert html_resp.status_code == 200
    assert "Infisical Secrets, PKI &amp; KMS Vault" in html_resp.text

    status_resp = client.get("/api/v1/infisical/status")
    assert status_resp.status_code == 200
    status_data = status_resp.json()
    assert status_data["repo_cloned"] is True
    assert status_data["compose_prod_present"] is True

    audit_resp = client.get("/api/v1/infisical/audit-env")
    assert audit_resp.status_code == 200
    assert audit_resp.json()["total_keys"] >= 10

    mutate_resp = client.post(
        "/api/v1/infisical/secrets/mutate",
        json={"operation": "set", "secret_name": "API_TEST_KEY", "secret_value": "val_123", "environment": "prod"},
    )
    assert mutate_resp.status_code == 200
    mutate_data = mutate_resp.json()
    assert mutate_data["status"] == "GATED_PENDING_APPROVAL"
    req_id = mutate_data["request_id"]

    pending_resp = client.get("/api/v1/infisical/pending-approvals")
    assert pending_resp.status_code == 200
    assert any(item["request_id"] == req_id for item in pending_resp.json()["pending"])

    decide_resp = client.post(
        f"/api/v1/infisical/approvals/{req_id}/decide",
        json={"decision": "APPROVED", "approver": "test_operator"},
    )
    assert decide_resp.status_code == 200
    assert decide_resp.json()["updated"] is True

    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "infisical_bridge.py"), "--status", "--json"],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=30,
        check=False,
    )
    assert proc.returncode == 0
    cli_json = json.loads(proc.stdout)
    assert cli_json["repo_cloned"] is True
    assert cli_json["compose_prod_present"] is True
