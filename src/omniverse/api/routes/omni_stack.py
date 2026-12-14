"""FastAPI routes & cockpit UI for Unified OMNIVERSE Skills, Agents, Swarm & 36-Tool MCP Stack."""

from __future__ import annotations

import html
from typing import Any

from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from omniverse.agents.unified_stack import UnifiedOmniStackEngine
from omniverse.mcp.server import OmniverseMCPServer
from omniverse.omega_atlas.agent_os import OmegaAgentOS
from omniverse.omega_atlas.security import Role, TenantContext


class AgentExecuteRequest(BaseModel):
    role_name: str = Field(default="Chief Intelligence Agent")
    prompt: str = Field(min_length=1)
    requested_tool: str | None = None
    tool_payload: dict[str, Any] = Field(default_factory=dict)
    tenant_id: str = "default"


class MCPCallRequest(BaseModel):
    tool_name: str
    arguments: dict[str, Any] = Field(default_factory=dict)


class StackVerifyRequest(BaseModel):
    build_root: str = "artifacts/world_builds_omni_stack"
    report_dir: str = "docs/artifacts"


def get_omni_stack_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/omni-stack/* endpoints."""
    router = APIRouter(prefix="/omni-stack", tags=["Unified Skills, Agents & MCP Stack"])

    @router.get("/inventory")
    def get_inventory(include_details: bool = False) -> dict[str, Any]:
        return UnifiedOmniStackEngine().get_inventory(include_details=include_details)

    @router.post("/verify-all")
    def verify_all(req: StackVerifyRequest) -> dict[str, Any]:
        return UnifiedOmniStackEngine().execute_all(
            build_root=req.build_root,
            report_dir=req.report_dir,
        )

    @router.post("/agent-execute")
    def agent_execute(req: AgentExecuteRequest) -> dict[str, Any]:
        try:
            ctx = TenantContext(
                tenant_id=req.tenant_id,
                actor_id="api_client",
                role=Role.ADMIN,
                rate_limit_rpm=500,
            )
            return OmegaAgentOS().execute_agent_task(
                ctx=ctx,
                role_name=req.role_name,
                prompt=req.prompt,
                requested_tool=req.requested_tool,
                tool_payload=req.tool_payload,
            )
        except Exception as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @router.get("/mcp/tools")
    def mcp_tools() -> dict[str, Any]:
        tools = OmniverseMCPServer().list_tools()
        return {"total": len(tools), "tools": tools}

    @router.post("/mcp/call")
    def mcp_call(req: MCPCallRequest) -> dict[str, Any]:
        try:
            out = OmniverseMCPServer().call_tool(req.tool_name, req.arguments)
            return {"status": "success", "tool_name": req.tool_name, "result": out}
        except Exception as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    return router


def render_omni_stack_html_response() -> HTMLResponse:
    """Render interactive terminal page showing all Skills, Agents, Swarm & MCP Tools."""
    inv = UnifiedOmniStackEngine().get_inventory(include_details=True)
    skill_badges = "".join(
        f"<span class='tag'>{html.escape(s['name'])}</span>"
        for s in inv.get("skills", [])
    )
    agent_items = "".join(
        f"<li><strong>{html.escape(a['role_name'])}</strong> <code>{html.escape(a['permission_tier'])}</code> — {html.escape(a['purpose'])}</li>"
        for a in inv.get("agent_os_roles", [])
    )
    mcp_items = "".join(
        f"<li><code>{html.escape(t['name'])}</code> — {html.escape(t['description'])}</li>"
        for t in inv.get("mcp_tools", [])
    )
    body = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>OMNIVERSE Unified Skills, Agents & MCP Cockpit</title>
<style>
  body {{ font-family: ui-monospace, Consolas, monospace; background: #090d16; color: #e2e8f0; margin: 0; padding: 24px; }}
  h1, h2 {{ color: #38bdf8; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px; margin: 16px 0; }}
  .card {{ background: #111827; border: 1px solid #1e293b; border-radius: 8px; padding: 14px; }}
  .val {{ font-size: 26px; font-weight: 700; color: #34d399; }}
  .tag {{ display: inline-block; background: #1e293b; color: #7dd3fc; border-radius: 4px; padding: 4px 8px; margin: 3px; font-size: 12px; }}
  ul {{ line-height: 1.5; }}
</style>
</head>
<body>
  <h1>OMNIVERSE SUPREME: ALL SKILLS, AGENTS, SWARM & MCP SERVER</h1>
  <div class="grid">
    <div class="card"><div>Workspace Skills</div><div class="val">{inv['skills_count']}</div></div>
    <div class="card"><div>AgentOS Roles</div><div class="val">{inv['agent_os_count']}</div></div>
    <div class="card"><div>Swarm Workforce</div><div class="val">{inv['swarm_fleet_count']}</div></div>
    <div class="card"><div>Internal Tools</div><div class="val">{inv['internal_tools_count']}</div></div>
    <div class="card"><div>MCP Tools</div><div class="val">{inv['mcp_tools_count']}</div></div>
  </div>
  <h2>Workspace Skills (.agents/skills/)</h2>
  <div>{skill_badges}</div>
  <h2>25 Least-Privilege OmegaAgentOS Roles</h2>
  <ul>{agent_items}</ul>
  <h2>Registered MCP Tools (JSON-RPC 2.0 Stdio + HTTP)</h2>
  <ul>{mcp_items}</ul>
</body>
</html>"""
    return HTMLResponse(content=body)
