"""Infisical Universal Auth & Secrets Client with SecurityGovernor HITL Governance.

Connects CASHFLOW INFINITY: OMNIVERSE to a self-hosted or cloud Infisical instance
over its native v1/v3 REST API using only Python's standard library (`urllib.request`),
while enforcing strict secret redaction and SecurityGovernor approval gates for
production secret mutations.
"""

from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from omniverse.core.security import ActionType, SecurityGovernor

PLACEHOLDER_MARKERS: tuple[str, ...] = (
    "replace_with_64_hex_chars",
    "your_key_here",
    "whsec_mock",
    "rzp_sec_mock",
    "rtgs_sec_mock",
    "omega_dev_secret_change_me",
    "omega_ro_change_me",
    "optional",
)


class InfisicalError(RuntimeError):
    """Raised when an Infisical API call fails or returns an invalid response."""

    def __init__(self, message: str, *, status_code: int | None = None, detail: str = "") -> None:
        super().__init__(message)
        self.status_code = status_code
        self.detail = detail


def redact_secret_value(value: str | None) -> str:
    """Return a non-reversible redacted marker for any secret string."""
    if value is None or value == "":
        return "[EMPTY]"
    return "[REDACTED]"


def _secret_fingerprint(value: str) -> str:
    """Return a short SHA-256 prefix for audit correlation without leaking the secret."""
    return hashlib.sha256(value.encode("utf-8")).hexdigest()[:12]


def _is_placeholder(value: str | None) -> bool:
    if value is None or not value.strip():
        return True
    lowered = value.strip().lower()
    return any(marker in lowered for marker in PLACEHOLDER_MARKERS)


@dataclass
class InfisicalConfig:
    """Connection & scope configuration for an Infisical instance."""

    site_url: str = field(default_factory=lambda: os.getenv("INFISICAL_SITE_URL", "http://localhost:8080").rstrip("/"))
    client_id: str | None = field(default_factory=lambda: os.getenv("INFISICAL_CLIENT_ID") or None)
    client_secret: str | None = field(default_factory=lambda: os.getenv("INFISICAL_CLIENT_SECRET") or None)
    project_slug: str = field(default_factory=lambda: os.getenv("INFISICAL_PROJECT_SLUG", "omniverse"))
    workspace_id: str | None = field(default_factory=lambda: os.getenv("INFISICAL_WORKSPACE_ID") or None)
    environment: str = field(default_factory=lambda: os.getenv("INFISICAL_ENV", "dev"))
    secret_path: str = field(default_factory=lambda: os.getenv("INFISICAL_SECRET_PATH", "/"))
    token: str | None = field(default_factory=lambda: os.getenv("INFISICAL_TOKEN") or None)
    timeout_sec: float = 5.0

    @property
    def is_configured(self) -> bool:
        """Return True when Universal Auth credentials or a static token are present."""
        return bool(self.token or (self.client_id and self.client_secret))


class InfisicalClient:
    """Zero-dependency HTTP client for Infisical Universal Auth (v1) & Raw Secrets (v3)."""

    def __init__(self, config: InfisicalConfig | None = None) -> None:
        self.config = config or InfisicalConfig()
        self._cached_token: str | None = self.config.token
        self._token_expires_at: float = float("inf") if self.config.token else 0.0

    def _request_json(
        self,
        method: str,
        path: str,
        *,
        query: dict[str, str] | None = None,
        body: dict[str, Any] | None = None,
        token: str | None = None,
    ) -> dict[str, Any]:
        base = self.config.site_url.rstrip("/")
        url = f"{base}{path}"
        if query:
            filtered = {k: v for k, v in query.items() if v is not None and v != ""}
            if filtered:
                url = f"{url}?{urllib.parse.urlencode(filtered)}"

        headers = {"Accept": "application/json", "Content-Type": "application/json"}
        if token:
            headers["Authorization"] = f"Bearer {token}"

        payload = json.dumps(body).encode("utf-8") if body is not None else None
        req = urllib.request.Request(url, data=payload, headers=headers, method=method.upper())
        try:
            with urllib.request.urlopen(req, timeout=self.config.timeout_sec) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                return json.loads(raw) if raw.strip() else {}
        except urllib.error.HTTPError as exc:
            err_body = ""
            try:
                err_body = exc.read().decode("utf-8", errors="replace")
            except (OSError, UnicodeDecodeError):
                err_body = ""
            raise InfisicalError(
                f"Infisical HTTP {exc.code} on {method.upper()} {path}",
                status_code=exc.code,
                detail=err_body,
            ) from exc
        except urllib.error.URLError as exc:
            raise InfisicalError(f"Infisical connection error: {exc.reason}", detail=str(exc.reason)) from exc
        except json.JSONDecodeError as exc:
            raise InfisicalError(f"Invalid JSON from Infisical on {path}: {exc}") from exc

    def _scope_params(
        self,
        *,
        environment: str | None = None,
        secret_path: str | None = None,
        project_slug: str | None = None,
        workspace_id: str | None = None,
    ) -> dict[str, str]:
        params: dict[str, str] = {
            "environment": environment or self.config.environment,
            "secretPath": secret_path or self.config.secret_path,
        }
        ws_id = workspace_id or self.config.workspace_id
        slug = project_slug or self.config.project_slug
        if ws_id:
            params["workspaceId"] = ws_id
        elif slug:
            params["workspaceSlug"] = slug
        return params

    def check_status(self) -> dict[str, Any]:
        """Probe GET /api/status on the configured Infisical server."""
        try:
            data = self._request_json("GET", "/api/status")
            return {
                "online": True,
                "site_url": self.config.site_url,
                "configured": self.config.is_configured,
                "upstream_status": data,
            }
        except InfisicalError as exc:
            return {
                "online": False,
                "site_url": self.config.site_url,
                "configured": self.config.is_configured,
                "error": str(exc),
            }

    def authenticate_universal_auth(self, *, force_refresh: bool = False) -> str:
        """Exchange Universal Auth clientId/clientSecret for a cached Bearer accessToken."""
        if not force_refresh and self._cached_token and time.time() < self._token_expires_at:
            return self._cached_token

        if not self.config.client_id or not self.config.client_secret:
            raise InfisicalError("Infisical Universal Auth credentials (client_id, client_secret) are not configured.")

        resp = self._request_json(
            "POST",
            "/api/v1/auth/universal-auth/login",
            body={
                "clientId": self.config.client_id,
                "clientSecret": self.config.client_secret,
            },
        )
        token = resp.get("accessToken")
        if not token:
            raise InfisicalError("Infisical Universal Auth response missing accessToken.")
        ttl = float(resp.get("expiresIn", 7200))
        self._cached_token = str(token)
        self._token_expires_at = time.time() + max(0.0, ttl - 30.0)
        return self._cached_token

    def list_secrets(
        self,
        *,
        environment: str | None = None,
        secret_path: str | None = None,
        project_slug: str | None = None,
        workspace_id: str | None = None,
    ) -> list[dict[str, Any]]:
        """List raw secrets for the configured project/environment."""
        token = self.authenticate_universal_auth()
        query = self._scope_params(
            environment=environment,
            secret_path=secret_path,
            project_slug=project_slug,
            workspace_id=workspace_id,
        )
        resp = self._request_json("GET", "/api/v3/secrets/raw", query=query, token=token)
        secrets_list = resp.get("secrets", [])
        return list(secrets_list) if isinstance(secrets_list, list) else []

    def get_secret(
        self,
        secret_name: str,
        *,
        environment: str | None = None,
        secret_path: str | None = None,
        project_slug: str | None = None,
        workspace_id: str | None = None,
    ) -> dict[str, Any]:
        """Fetch a single raw secret by name."""
        token = self.authenticate_universal_auth()
        query = self._scope_params(
            environment=environment,
            secret_path=secret_path,
            project_slug=project_slug,
            workspace_id=workspace_id,
        )
        encoded_name = urllib.parse.quote(secret_name, safe="")
        resp = self._request_json("GET", f"/api/v3/secrets/raw/{encoded_name}", query=query, token=token)
        return dict(resp.get("secret", resp))

    def set_secret(
        self,
        secret_name: str,
        secret_value: str,
        *,
        environment: str | None = None,
        secret_path: str | None = None,
        project_slug: str | None = None,
        workspace_id: str | None = None,
        secret_comment: str = "",
    ) -> dict[str, Any]:
        """Create or update a raw secret in Infisical."""
        token = self.authenticate_universal_auth()
        scope = self._scope_params(
            environment=environment,
            secret_path=secret_path,
            project_slug=project_slug,
            workspace_id=workspace_id,
        )
        body = {
            **scope,
            "secretValue": secret_value,
            "secretComment": secret_comment,
            "type": "shared",
        }
        encoded_name = urllib.parse.quote(secret_name, safe="")
        try:
            resp = self._request_json("PATCH", f"/api/v3/secrets/raw/{encoded_name}", body=body, token=token)
        except InfisicalError as exc:
            if exc.status_code == 404:
                resp = self._request_json("POST", f"/api/v3/secrets/raw/{encoded_name}", body=body, token=token)
            else:
                raise
        return dict(resp.get("secret", resp))

    def delete_secret(
        self,
        secret_name: str,
        *,
        environment: str | None = None,
        secret_path: str | None = None,
        project_slug: str | None = None,
        workspace_id: str | None = None,
    ) -> dict[str, Any]:
        """Delete a raw secret in Infisical."""
        token = self.authenticate_universal_auth()
        scope = self._scope_params(
            environment=environment,
            secret_path=secret_path,
            project_slug=project_slug,
            workspace_id=workspace_id,
        )
        encoded_name = urllib.parse.quote(secret_name, safe="")
        resp = self._request_json("DELETE", f"/api/v3/secrets/raw/{encoded_name}", body=scope, token=token)
        return dict(resp.get("secret", resp))


class OmniverseSecretVault:
    """Unified OMNIVERSE secret resolver with SecurityGovernor HITL gating and hygiene auditing."""

    def __init__(
        self,
        client: InfisicalClient | None = None,
        governor: SecurityGovernor | None = None,
    ) -> None:
        self.client = client or InfisicalClient()
        self.governor = governor or SecurityGovernor(strict_mode=True)

    def resolve_secret(self, key: str, *, default: str | None = None, environment: str | None = None) -> str | None:
        """Resolve a secret from Infisical (if configured/reachable), then os.environ, then default."""
        if self.client.config.is_configured:
            try:
                rec = self.client.get_secret(key, environment=environment)
                val = rec.get("secretValue")
                if val is not None:
                    return str(val)
            except InfisicalError:
                pass
        env_val = os.getenv(key)
        if env_val is not None:
            return env_val
        return default

    def list_redacted_secrets(self, *, environment: str | None = None) -> list[dict[str, Any]]:
        """List Infisical secrets with values strictly redacted for safe display."""
        items = self.client.list_secrets(environment=environment)
        out: list[dict[str, Any]] = []
        for item in items:
            raw_val = str(item.get("secretValue", ""))
            out.append(
                {
                    "secretKey": item.get("secretKey", ""),
                    "environment": item.get("environment", environment or self.client.config.environment),
                    "secretPath": item.get("secretPath", self.client.config.secret_path),
                    "version": item.get("version", 1),
                    "value": redact_secret_value(raw_val),
                    "fingerprint_sha256_12": _secret_fingerprint(raw_val) if raw_val else None,
                }
            )
        return out

    def mutate_secret_governed(
        self,
        *,
        operation: str,
        secret_name: str,
        secret_value: str | None = None,
        environment: str | None = None,
        approval_req_id: str | None = None,
    ) -> dict[str, Any]:
        """Stage or execute a secret mutation under SecurityGovernor HITL approval."""
        target_env = (environment or self.client.config.environment).strip().lower()
        op = operation.strip().lower()
        if op not in {"set", "delete"}:
            raise ValueError(f"Unsupported secret operation: {operation!r}")

        is_protected = target_env in {"prod", "production", "staging"} or op == "delete"
        if is_protected and self.governor.strict_mode:
            permitted = bool(
                approval_req_id and self.governor.is_permitted(ActionType.DATABASE_MIGRATION, req_id=approval_req_id)
            )
            if not permitted:
                details = {
                    "operation": op,
                    "secret_name": secret_name,
                    "environment": target_env,
                    "value_fingerprint": _secret_fingerprint(secret_value) if secret_value else None,
                }
                req_id = self.governor.request_approval(ActionType.DATABASE_MIGRATION, details)
                return {
                    "status": "GATED_PENDING_APPROVAL",
                    "request_id": req_id,
                    "operation": op,
                    "secret_name": secret_name,
                    "environment": target_env,
                }

        if op == "set":
            if secret_value is None:
                raise ValueError("secret_value is required for 'set' operation")
            res = self.client.set_secret(secret_name, secret_value, environment=target_env)
            return {
                "status": "MUTATION_APPLIED",
                "operation": "set",
                "secret_name": secret_name,
                "environment": target_env,
                "value": redact_secret_value(secret_value),
                "version": res.get("version", 1),
            }

        self.client.delete_secret(secret_name, environment=target_env)
        return {
            "status": "MUTATION_APPLIED",
            "operation": "delete",
            "secret_name": secret_name,
            "environment": target_env,
        }

    def audit_env_hygiene(self, env_example_path: Path, env_path: Path | None = None) -> dict[str, Any]:
        """Inspect `.env.example` keys against `.env` and os.environ without exposing secret values."""
        if not env_example_path.is_file():
            raise FileNotFoundError(f"Missing env template: {env_example_path}")

        env_overrides: dict[str, str] = {}
        if env_path and env_path.is_file():
            for line in env_path.read_text(encoding="utf-8", errors="replace").splitlines():
                stripped = line.strip()
                if not stripped or stripped.startswith("#") or "=" not in stripped:
                    continue
                k, v = stripped.split("=", 1)
                env_overrides[k.strip()] = v.strip()

        keys_audited: list[dict[str, Any]] = []
        placeholder_count = 0
        configured_count = 0

        for line in env_example_path.read_text(encoding="utf-8", errors="replace").splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or "=" not in stripped:
                continue
            k, template_val = stripped.split("=", 1)
            key = k.strip()
            effective_val = os.getenv(key) or env_overrides.get(key) or template_val.strip()
            placeholder = _is_placeholder(effective_val)
            if placeholder:
                placeholder_count += 1
            else:
                configured_count += 1
            keys_audited.append(
                {
                    "key": key,
                    "status": "PLACEHOLDER_OR_EMPTY" if placeholder else "CONFIGURED",
                    "source": "os.environ"
                    if os.getenv(key) is not None
                    else ("dotenv" if key in env_overrides else "template_default"),
                    "redacted_value": redact_secret_value(effective_val),
                }
            )

        return {
            "template_path": str(env_example_path),
            "total_keys": len(keys_audited),
            "configured_count": configured_count,
            "placeholder_or_empty_count": placeholder_count,
            "infisical_configured": self.client.config.is_configured,
            "keys": keys_audited,
        }
