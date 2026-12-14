"""FastAPI routes & Interactive Console for Infisical Secrets, PKI & KMS Integration."""

from __future__ import annotations

import html
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.core.secrets import InfisicalClient, InfisicalError, OmniverseSecretVault
from omniverse.core.security import SecurityGovernor

REPO_ROOT = Path(__file__).resolve().parents[4]


class SecretMutateRequest(BaseModel):
    operation: str = "set"
    secret_name: str
    secret_value: str | None = None
    environment: str = "prod"
    approval_req_id: str | None = None


class ApprovalDecisionRequest(BaseModel):
    decision: str = "APPROVED"
    approver: str = "human_operator"


def render_infisical_html() -> str:
    """Render CSP-safe interactive Infisical Secrets & KMS Governance Console."""
    title = html.escape("OMNIVERSE Infisical Secrets & KMS Vault")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>{title}</title>
  <style>
    body {{ font-family: system-ui, -apple-system, sans-serif; background: #0b1020; color: #e2e8f0; margin: 0; padding: 24px; }}
    .card {{ background: #111827; border: 1px solid #1f2937; border-radius: 10px; padding: 18px; margin-bottom: 16px; }}
    h1 {{ margin: 0 0 8px 0; font-size: 22px; color: #38bdf8; }}
    h2 {{ margin: 0 0 10px 0; font-size: 16px; color: #a5b4fc; }}
    button {{ background: #2563eb; color: #fff; border: 0; border-radius: 6px; padding: 8px 14px; cursor: pointer; margin-right: 8px; }}
    button:hover {{ background: #1d4ed8; }}
    pre {{ background: #020617; border: 1px solid #1e293b; border-radius: 8px; padding: 12px; overflow-x: auto; font-size: 12px; }}
    .badge {{ display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 12px; background: #1e293b; color: #93c5fd; }}
  </style>
</head>
<body>
  <div class="card">
    <h1>Infisical Secrets, PKI &amp; KMS Vault</h1>
    <span class="badge">SecurityGovernor HITL Enforced</span>
    <span class="badge">Zero Plaintext Secret Logging</span>
    <p>Unified Infisical Universal Auth, <code>.env</code> hygiene audit, and production secret mutation approval gate.</p>
    <button id="btn-status">Refresh Status</button>
    <button id="btn-audit">Audit .env Hygiene</button>
    <button id="btn-pending">Pending HITL Approvals</button>
  </div>
  <div class="card">
    <h2>Live Telemetry</h2>
    <pre id="output">Loading Infisical status...</pre>
  </div>
  <script>
    async function loadJson(url) {{
      const out = document.getElementById('output');
      try {{
        const res = await fetch(url);
        const data = await res.json();
        out.textContent = JSON.stringify(data, null, 2);
      }} catch (err) {{
        out.textContent = 'Request failed: ' + err;
      }}
    }}
    document.getElementById('btn-status').addEventListener('click', () => loadJson('/api/v1/infisical/status'));
    document.getElementById('btn-audit').addEventListener('click', () => loadJson('/api/v1/infisical/audit-env'));
    document.getElementById('btn-pending').addEventListener('click', () => loadJson('/api/v1/infisical/pending-approvals'));
    loadJson('/api/v1/infisical/status');
  </script>
</body>
</html>"""


def get_infisical_router(
    *,
    vault: OmniverseSecretVault | None = None,
    repo_root: Path | None = None,
) -> APIRouter:
    """Create FastAPI router exposing /api/v1/infisical/* endpoints."""
    router = APIRouter(prefix="/infisical", tags=["Infisical Secrets & KMS"])
    root = (repo_root or REPO_ROOT).resolve()
    shared_vault = vault or OmniverseSecretVault(client=InfisicalClient(), governor=SecurityGovernor(strict_mode=True))

    @router.get("/status")
    def get_status() -> dict[str, Any]:
        infisical_dir = root / "infisical"
        env_example = root / ".env.example"
        hygiene = shared_vault.audit_env_hygiene(env_example, root / ".env") if env_example.is_file() else None
        return {
            "repo_cloned": infisical_dir.is_dir(),
            "compose_prod_present": (infisical_dir / "docker-compose.prod.yml").is_file(),
            "live_server": shared_vault.client.check_status(),
            "pending_approvals_count": len(shared_vault.governor.get_pending_requests()),
            "env_hygiene_summary": (
                {
                    "total_keys": hygiene["total_keys"],
                    "configured_count": hygiene["configured_count"],
                    "placeholder_or_empty_count": hygiene["placeholder_or_empty_count"],
                }
                if hygiene
                else None
            ),
        }

    @router.get("/audit-env")
    def audit_env() -> dict[str, Any]:
        env_example = root / ".env.example"
        if not env_example.is_file():
            raise HTTPException(status_code=404, detail=".env.example not found")
        return shared_vault.audit_env_hygiene(env_example, root / ".env")

    @router.get("/secrets")
    def list_secrets(environment: str | None = Query(default=None)) -> dict[str, Any]:
        try:
            items = shared_vault.list_redacted_secrets(environment=environment)
            return {"total": len(items), "secrets": items}
        except InfisicalError as exc:
            raise HTTPException(status_code=exc.status_code or 503, detail=str(exc)) from exc

    @router.post("/secrets/mutate")
    def mutate_secret(req: SecretMutateRequest) -> dict[str, Any]:
        try:
            return shared_vault.mutate_secret_governed(
                operation=req.operation,
                secret_name=req.secret_name,
                secret_value=req.secret_value,
                environment=req.environment,
                approval_req_id=req.approval_req_id,
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except InfisicalError as exc:
            raise HTTPException(status_code=exc.status_code or 502, detail=str(exc)) from exc

    @router.get("/pending-approvals")
    def pending_approvals() -> dict[str, Any]:
        pending = shared_vault.governor.get_pending_requests()
        return {"total": len(pending), "pending": list(pending.values())}

    @router.post("/approvals/{request_id}/decide")
    def decide_approval(request_id: str, req: ApprovalDecisionRequest) -> dict[str, Any]:
        decision = req.decision.strip().upper()
        if decision == "APPROVED":
            ok = shared_vault.governor.grant_approval(request_id, approver=req.approver)
        elif decision == "REJECTED":
            ok = shared_vault.governor.reject_approval(request_id)
        else:
            raise HTTPException(status_code=400, detail="decision must be APPROVED or REJECTED")
        if not ok:
            raise HTTPException(status_code=404, detail=f"Approval request {request_id!r} not found")
        return {"request_id": request_id, "decision": decision, "updated": True}

    return router


def render_infisical_html_response() -> HTMLResponse:
    """Serve interactive Infisical Secrets & KMS Governance console."""
    return HTMLResponse(content=render_infisical_html())
