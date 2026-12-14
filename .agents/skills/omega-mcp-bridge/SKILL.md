---
name: omega-mcp-bridge
description: Operates and verifies the 36-tool OMNIVERSE MCP Server (OmniverseMCPServer), JSON-RPC 2.0 stdio transport (omniverse.mcp.stdio_server), omega-mcp CLI package, and Antigravity plugin mcp_config.json integration.
---

# OMNIVERSE MCP Bridge (`omniverse-mcp` + `omega-mcp`)

Use this skill when connecting Google Antigravity, Claude Desktop, Cursor, or external agent harnesses to OMNIVERSE over MCP (`stdio` JSON-RPC 2.0 or Python `OmniverseMCPServer`), inspecting registered MCP tools/resources/prompts, or testing MCP tool execution.

## Transport Entrypoints

```powershell
# Run full 36-tool JSON-RPC 2.0 MCP stdio server (tools, resources, prompts)
python -u -m omniverse.mcp.stdio_server

# Standalone omega-mcp CLI (automatically bridges all 36+ repo tools when run in workspace)
python -u -m omega_mcp.cli list
```

## Workspace Plugin Integration
- Bundled plugin: `.agents/plugins/omniverse-supreme/mcp_config.json`
- HTTP inspection endpoints: `GET /api/v1/omni-stack/mcp/tools` and `POST /api/v1/omni-stack/mcp/call`
- Verification gate: run `pytest tests/test_mcp.py tests/test_omega_mcp_package.py tests/test_all_skills_agents_mcp_stack.py` and require 100% passing tests.
