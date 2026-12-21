"""Google Antigravity Streamable HTTP MCP Server & MCP App UI (`ui://omniverse/console.html`)."""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

from fastapi import APIRouter, Request, Response
from fastapi.responses import JSONResponse

MCP_APP_CONSOLE_URI = "ui://omniverse/console.html"
MCP_APP_MIME_TYPE = "text/html;profile=mcp-app"
REPO_ROOT = Path(__file__).resolve().parents[3]

router = APIRouter(prefix="/mcp", tags=["Antigravity MCP Server"])


def render_mcp_app_console_html() -> str:
    """Render a self-contained Antigravity MCP App HTML view complying with strict default CSP."""
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer

    stdio = OmniverseStdioMCPServer()
    tools = stdio._list_mcp_tools()
    resources = stdio._list_resources()
    prompts = stdio._list_prompts()

    tool_rows = "\n".join(
        f"<tr><td><code>{html.escape(t['name'])}</code></td><td>{html.escape(t['description'])}</td></tr>"
        for t in tools[:30]
    )
    res_rows = "\n".join(
        f"<tr><td><code>{html.escape(r['uri'])}</code></td><td>{html.escape(r['mimeType'])}</td><td>{html.escape(r['name'])}</td></tr>"
        for r in resources
    )
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>OMNIVERSE MCP App Console</title>
  <style>
    :root {{
      --bg: var(--color-background-primary, #0b1120);
      --bg-card: var(--color-background-secondary, #111827);
      --fg: var(--color-text-primary, #e2e8f0);
      --muted: var(--color-text-secondary, #94a3b8);
      --border: var(--color-border-primary, #1e293b);
      --accent: var(--color-text-info, #38bdf8);
      font-family: var(--font-sans, system-ui, -apple-system, sans-serif);
    }}
    body {{ margin: 0; padding: 16px; background: var(--bg); color: var(--fg); }}
    h1 {{ margin: 0 0 6px; font-size: 1.2rem; }}
    .meta {{ color: var(--muted); font-size: 0.85rem; margin-bottom: 14px; }}
    .grid {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; margin-bottom: 14px; }}
    .card {{ background: var(--bg-card); border: 1px solid var(--border); border-radius: 10px; padding: 12px; }}
    .num {{ font-size: 1.25rem; font-weight: 700; color: var(--accent); }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.8rem; margin-top: 6px; }}
    th, td {{ text-align: left; padding: 6px 8px; border-bottom: 1px solid var(--border); vertical-align: top; }}
    th {{ color: var(--muted); }}
    code {{ color: var(--accent); font-size: 0.78rem; }}
    section {{ background: var(--bg-card); border: 1px solid var(--border); border-radius: 10px; padding: 12px; margin-bottom: 12px; }}
  </style>
</head>
<body>
  <h1>OMNIVERSE Antigravity MCP Console</h1>
  <div class="meta">Protocol <code>2024-11-05</code> &middot; Transports: <code>stdio</code> + <code>Streamable HTTP (/mcp)</code> &middot; SecurityGovernor HITL enforced</div>
  <div class="grid">
    <div class="card"><div class="meta">MCP Tools</div><div class="num">{len(tools)}</div></div>
    <div class="card"><div class="meta">Resources</div><div class="num">{len(resources)}</div></div>
    <div class="card"><div class="meta">Prompts</div><div class="num">{len(prompts)}</div></div>
  </div>
  <section>
    <strong>Registered Resources (including MCP App UI)</strong>
    <table><thead><tr><th>URI</th><th>MIME</th><th>Name</th></tr></thead><tbody>{res_rows}</tbody></table>
  </section>
  <section>
    <strong>MCP Tools (first 30 of {len(tools)})</strong>
    <table><thead><tr><th>Tool</th><th>Description</th></tr></thead><tbody>{tool_rows}</tbody></table>
  </section>
</body>
</html>"""


def build_antigravity_mcp_configs(repo_root: Path | None = None) -> dict[str, dict[str, Any]]:
    """Build valid Google Antigravity `mcp_config.json` payloads for stdio, Streamable HTTP, and plugin modes."""
    root = str((repo_root or REPO_ROOT).resolve())
    return {
        "stdio": {
            "mcpServers": {
                "omniverse-mcp": {
                    "command": "python",
                    "args": ["-u", "-m", "omniverse.mcp.stdio_server"],
                    "env": {
                        "PYTHONPATH": f"{root}/src",
                        "PYTHONIOENCODING": "utf-8",
                    },
                },
                "omega-mcp": {
                    "command": "python",
                    "args": ["-u", "-m", "omega_mcp.cli", "serve"],
                    "env": {
                        "PYTHONPATH": f"{root}/src;{root}/packages/omega-mcp/src",
                        "PYTHONIOENCODING": "utf-8",
                    },
                },
            }
        },
        "http": {
            "mcpServers": {
                "omniverse-remote": {
                    "serverUrl": "https://your-omniverse-host.example/mcp",
                    "headers": {
                        "Authorization": "Bearer ${OMNIVERSE_MCP_TOKEN}",
                    },
                }
            }
        },
        "plugin": {
            "mcpServers": {
                "omniverse-mcp": {
                    "command": "python",
                    "args": ["-u", "-m", "omniverse.mcp.stdio_server"],
                    "env": {
                        "PYTHONPATH": "${PLUGIN_ROOT}/src",
                        "OMNIVERSE_DATA_DIR": "${PLUGIN_DATA}",
                        "PYTHONIOENCODING": "utf-8",
                    },
                }
            }
        },
    }


@router.get("/info")
async def mcp_info() -> dict[str, Any]:
    """Return Google Antigravity MCP server descriptor and surface counts."""
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer

    stdio = OmniverseStdioMCPServer()
    return {
        "name": "omniverse-mcp",
        "version": "2.0.0",
        "protocolVersion": stdio.PROTOCOL_VERSION,
        "transports": ["stdio", "streamable-http"],
        "endpoint": "/mcp",
        "ui_resource_uri": MCP_APP_CONSOLE_URI,
        "ui_mime_type": MCP_APP_MIME_TYPE,
        "tools_count": len(stdio._list_mcp_tools()),
        "resources_count": len(stdio._list_resources()),
        "prompts_count": len(stdio._list_prompts()),
        "hitl_policy": "SecurityGovernor + PendingActionsQueue",
    }


@router.get("/config")
async def mcp_config() -> dict[str, Any]:
    """Return ready-to-use Google Antigravity `mcp_config.json` templates (zero secrets)."""
    return {
        "global_config_path": "~/.gemini/config/mcp_config.json",
        "templates": build_antigravity_mcp_configs(),
    }


@router.post("")
async def mcp_streamable_http(request: Request) -> Response:
    """Handle JSON-RPC 2.0 MCP messages over Streamable HTTP transport."""
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer

    raw = await request.body()
    try:
        payload = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        return JSONResponse(
            status_code=400,
            content={"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": f"Parse error: {exc}"}},
        )
    if not isinstance(payload, dict):
        return JSONResponse(
            status_code=400,
            content={"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid Request: expected object"}},
        )

    resp = OmniverseStdioMCPServer().handle_request(payload)
    if resp is None:
        return Response(status_code=202)
    return JSONResponse(status_code=200, content=resp)
