"""Tests for Google Antigravity Streamable HTTP MCP Server, MCP App UI, and config templates."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

from omniverse.api.app import create_app

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_mcp_info_and_config_templates() -> None:
    """Verify /mcp/info metadata and valid Antigravity mcp_config.json templates (no legacy keys or secrets)."""
    client = TestClient(create_app())

    info = client.get("/mcp/info")
    assert info.status_code == 200
    body = info.json()
    assert body["name"] == "omniverse-mcp"
    assert "stdio" in body["transports"]
    assert "streamable-http" in body["transports"]
    assert body["ui_resource_uri"] == "ui://omniverse/console.html"
    assert body["ui_mime_type"] == "text/html;profile=mcp-app"
    assert body["tools_count"] >= 95
    assert body["resources_count"] >= 25
    assert body["prompts_count"] >= 21

    cfg = client.get("/mcp/config")
    assert cfg.status_code == 200
    templates = cfg.json()["templates"]
    assert "stdio" in templates and "http" in templates and "plugin" in templates
    assert "command" in templates["stdio"]["mcpServers"]["omniverse-mcp"]
    assert "serverUrl" in templates["http"]["mcpServers"]["omniverse-remote"]
    raw = json.dumps(templates)
    assert "httpUrl" not in raw and "sseUrl" not in raw

    for fname in ("mcp_config.stdio.json", "mcp_config.http.json", "mcp_config.plugin.json"):
        path = REPO_ROOT / "deploy" / "antigravity_mcp" / fname
        assert path.is_file(), f"Missing {path}"
        parsed = json.loads(path.read_text(encoding="utf-8"))
        assert "mcpServers" in parsed


def test_mcp_streamable_http_jsonrpc_roundtrip() -> None:
    """Verify full JSON-RPC 2.0 MCP round-trip over Streamable HTTP POST /mcp."""
    client = TestClient(create_app())

    r_init = client.post("/mcp", json={"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    assert r_init.status_code == 200
    assert r_init.json()["result"]["serverInfo"]["name"] == "omniverse-mcp"

    r_notif = client.post("/mcp", json={"jsonrpc": "2.0", "method": "notifications/initialized"})
    assert r_notif.status_code == 202

    r_ping = client.post("/mcp", json={"jsonrpc": "2.0", "id": 2, "method": "ping"})
    assert r_ping.status_code == 200
    assert r_ping.json()["result"] == {}

    r_tools = client.post("/mcp", json={"jsonrpc": "2.0", "id": 3, "method": "tools/list"})
    assert r_tools.status_code == 200
    assert len(r_tools.json()["result"]["tools"]) >= 95

    r_call = client.post(
        "/mcp",
        json={"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "investments_overview", "arguments": {}}},
    )
    assert r_call.status_code == 200
    assert r_call.json()["result"]["isError"] is False

    r_res = client.post("/mcp", json={"jsonrpc": "2.0", "id": 5, "method": "resources/list"})
    assert r_res.status_code == 200
    uris = {r["uri"] for r in r_res.json()["result"]["resources"]}
    assert "ui://omniverse/console.html" in uris

    r_ui = client.post(
        "/mcp",
        json={"jsonrpc": "2.0", "id": 6, "method": "resources/read", "params": {"uri": "ui://omniverse/console.html"}},
    )
    assert r_ui.status_code == 200
    item = r_ui.json()["result"]["contents"][0]
    assert item["mimeType"] == "text/html;profile=mcp-app"
    assert "OMNIVERSE Antigravity MCP Console" in item["text"]
    assert len(item["text"].encode("utf-8")) < 10 * 1024 * 1024

    r_bad_method = client.post("/mcp", json={"jsonrpc": "2.0", "id": 7, "method": "nonexistent/method"})
    assert r_bad_method.status_code == 200
    assert r_bad_method.json()["error"]["code"] == -32601

    r_bad_json = client.post("/mcp", content=b"{not-json", headers={"content-type": "application/json"})
    assert r_bad_json.status_code == 400


def test_stdio_mcp_stdout_is_pure_jsonrpc() -> None:
    """Verify stdio transport emits strictly valid JSON-RPC lines on stdout with zero stray output."""
    req_lines = "\n".join(
        [
            json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}),
            json.dumps({"jsonrpc": "2.0", "id": 2, "method": "resources/read", "params": {"uri": "ui://omniverse/console.html"}}),
        ]
    ) + "\n"
    proc = subprocess.run(
        [sys.executable, "-u", "-m", "omniverse.mcp.stdio_server"],
        input=req_lines,
        text=True,
        capture_output=True,
        cwd=str(REPO_ROOT),
        timeout=60,
        check=False,
    )
    assert proc.returncode == 0
    lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
    assert len(lines) == 2
    msgs = [json.loads(ln) for ln in lines]
    assert msgs[0]["result"]["serverInfo"]["name"] == "omniverse-mcp"
    assert msgs[1]["result"]["contents"][0]["mimeType"] == "text/html;profile=mcp-app"
