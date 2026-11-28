"""FastAPI routes & dark-mode interactive Console for Cosmos-300 (V100,000.0)."""

from __future__ import annotations

import html
from typing import Any, Dict, Optional

from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from omniverse.cosmos300 import (
    DOMAIN_SUMMARIES,
    Cosmos300Engine,
    MasteryLevel,
    list_projects,
)

# Dedicated engine instance tracking API executions and audit chain
_api_engine = Cosmos300Engine(strict_governance=True)


class CosmosExecuteRequest(BaseModel):
    """Execution parameters for an individual Cosmos-300 system."""

    params: Dict[str, Any] = Field(default_factory=dict)


class CosmosBatchRequest(BaseModel):
    """Batch execution parameters across all 300 Cosmos-300 systems."""

    primary: int = 12
    secondary: int = 4


def get_cosmos300_router() -> APIRouter:
    """Build FastAPI router exposing Cosmos-300 catalog, execution, and audit endpoints."""
    router = APIRouter(prefix="/cosmos300", tags=["Cosmos-300 Apex Matrix"])

    @router.get("/catalog")
    def get_catalog(
        level: Optional[str] = None,
        domain: Optional[str] = None,
        search: Optional[str] = None,
    ) -> Dict[str, Any]:
        specs = list_projects(level=level, domain=domain, search=search)
        return {
            "version": "V100,000.0-APEX-COSMOS",
            "total": len(specs),
            "levels": len(MasteryLevel),
            "domains": len(DOMAIN_SUMMARIES),
            "domain_summaries": DOMAIN_SUMMARIES,
            "projects": [
                {
                    "project_id": p.project_id,
                    "slug": p.slug,
                    "name": p.name,
                    "level": p.level.value,
                    "domain_code": p.domain_code,
                    "domain_name": p.domain_name,
                    "core_alignment": p.core_alignment.value,
                    "governance": p.governance.value,
                    "algorithm": p.algorithm,
                    "metric_name": p.metric_name,
                    "invariant_name": p.invariant_name,
                    "displaces": p.displaces,
                    "sla_ms": p.sla_ms,
                }
                for p in specs
            ],
        }

    @router.post("/execute/{project_id}")
    def execute_single(
        project_id: int,
        payload: Optional[CosmosExecuteRequest] = None,
    ) -> Dict[str, Any]:
        try:
            params = payload.params if payload else {}
            res = _api_engine.execute_project(project_id, params=params)
            return res.to_dict()
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc

    @router.post("/execute-all")
    def execute_all(payload: Optional[CosmosBatchRequest] = None) -> Dict[str, Any]:
        req = payload or CosmosBatchRequest()
        return _api_engine.execute_all(primary=req.primary, secondary=req.secondary)

    @router.get("/audit-verify")
    def audit_verify() -> Dict[str, Any]:
        return {
            "total_entries": len(_api_engine.ledger),
            "chain_intact": _api_engine.verify_chain(),
            "terminal_sha256": _api_engine.ledger[-1]["sha256_seal"] if _api_engine.ledger else None,
        }

    return router


def render_cosmos300_console_html() -> str:
    """Render dark-mode HTML interactive console for the 300-project Cosmos matrix."""
    specs = list_projects()
    domain_cards = []
    for dom in DOMAIN_SUMMARIES:
        code = html.escape(dom["domain_code"])
        name = html.escape(dom["domain_name"])
        lvl = html.escape(dom["level"])
        core = html.escape(dom["core_alignment"])
        domain_cards.append(
            f'<div class="card"><div class="badge">{code} · {lvl}</div>'
            f"<h3>{name}</h3><p>{dom['project_count']} Systems · {core}</p></div>"
        )
    cards_html = "\n".join(domain_cards)
    sample_rows = []
    for s in specs[:12]:
        sample_rows.append(
            f"<tr><td>#{s.project_id:03d}</td><td>{html.escape(s.name)}</td>"
            f"<td>{html.escape(s.level.value)}</td><td>{html.escape(s.domain_code)}</td>"
            f"<td>{html.escape(s.governance.value)}</td></tr>"
        )
    rows_html = "\n".join(sample_rows)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <title>OMNIVERSE V100,000.0 APEX-COSMOS — 300 Sovereign Systems</title>
  <style>
    body {{ font-family: system-ui, -apple-system, sans-serif; background: #070b14; color: #e2e8f0; margin: 2rem; }}
    h1 {{ color: #38bdf8; margin-bottom: 0.25rem; }}
    .sub {{ color: #94a3b8; margin-bottom: 1.5rem; }}
    .controls {{ display: flex; gap: 0.75rem; margin-bottom: 1.5rem; flex-wrap: wrap; }}
    button {{ background: #0284c7; color: #fff; border: 0; padding: 0.65rem 1.1rem; border-radius: 6px; cursor: pointer; font-weight: 600; }}
    button:hover {{ background: #0369a1; }}
    pre {{ background: #0f172a; border: 1px solid #1e293b; padding: 1rem; border-radius: 8px; overflow-x: auto; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 0.9rem; margin-bottom: 2rem; }}
    .card {{ background: #0f172a; border: 1px solid #1e293b; border-radius: 8px; padding: 0.9rem; }}
    .badge {{ font-size: 0.75rem; color: #38bdf8; font-weight: 600; margin-bottom: 0.25rem; }}
    table {{ width: 100%; border-collapse: collapse; background: #0f172a; border-radius: 8px; overflow: hidden; }}
    th, td {{ text-align: left; padding: 0.65rem 0.9rem; border-bottom: 1px solid #1e293b; font-size: 0.9rem; }}
    th {{ color: #7dd3fc; background: #1e293b; }}
  </style>
</head>
<body>
  <h1>OMNIVERSE V100,000.0 APEX-COSMOS</h1>
  <p class="sub">300 Sovereign Systems across 6 Progressive Mastery Levels &amp; 30 Domains · Air-Gapped Security Governor Enforced</p>
  <div class="controls">
    <button onclick="runBatch()">Execute All 300 Systems &amp; Seal Chain</button>
    <button onclick="verifyAudit()">Verify SHA-256 Chain</button>
  </div>
  <pre id="telemetry">Ready: 300 / 300 Systems Registered (Levels 1-6 | Domains D01-D30)</pre>
  <h2>30 Domain Matrix (10 Systems / Domain)</h2>
  <div class="grid">{cards_html}</div>
  <h2>Lead Systems Preview (of 300)</h2>
  <table>
    <thead><tr><th>ID</th><th>System</th><th>Level</th><th>Domain</th><th>Governance</th></tr></thead>
    <tbody>{rows_html}</tbody>
  </table>
  <script>
    async function runBatch() {{
      const r = await fetch('/api/v1/cosmos300/execute-all', {{method: 'POST', headers: {{'Content-Type': 'application/json'}}, body: JSON.stringify({{primary: 12, secondary: 4}})}});
      document.getElementById('telemetry').textContent = JSON.stringify(await r.json(), null, 2);
    }}
    async function verifyAudit() {{
      const r = await fetch('/api/v1/cosmos300/audit-verify');
      document.getElementById('telemetry').textContent = JSON.stringify(await r.json(), null, 2);
    }}
  </script>
</body>
</html>"""


def render_cosmos300_html_response() -> HTMLResponse:
    """FastAPI HTMLResponse wrapper for /cosmos300 console."""
    return HTMLResponse(content=render_cosmos300_console_html())
