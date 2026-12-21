# Building & Connecting MCP Servers in Google Antigravity

This guide covers connecting **OMNIVERSE MCP** (`95` tools, `25` resources including `ui://omniverse/console.html`, `21` prompts) and **`omega-mcp`** (`97` tools) to **Google Antigravity**.

## 1. Global Config Location
`~/.gemini/config/mcp_config.json`

## 2. Transports Supported
- **Local `stdio` (`mcp_config.stdio.json`):** Uses `command`, `args`, and `env`. Never print non-JSON-RPC text to `stdout`; all logs go strictly to `stderr`.
- **Remote Streamable HTTP (`mcp_config.http.json`):** Uses `serverUrl` over HTTPS (`POST /mcp` JSON-RPC 2.0, `202` for notifications, `200` JSON for requests). Do **not** use legacy `httpUrl` or `sseUrl`. For protected endpoints, supply `headers.Authorization` or `oauth.clientId`/`oauth.clientSecret`.
- **Plugin Bundle (`mcp_config.plugin.json`):** Expands `${PLUGIN_ROOT}` and `${PLUGIN_DATA}` inside `~/.gemini/config/plugins/<name>/mcp_config.json`.

## 3. MCP App UI Resource
- URI: `ui://omniverse/console.html`
- MIME type: `text/html;profile=mcp-app`
- Self-contained HTML complying with strict `default-src 'none'` CSP and Antigravity host CSS variables (`--color-background-primary`, `--color-text-primary`, `--font-sans`).

## 4. Verification
- Live server endpoints: `GET /mcp/info`, `GET /mcp/config`, `POST /mcp`
- Automated test suite: `pytest tests/test_antigravity_mcp_servers.py tests/test_mcp.py tests/test_omega_mcp_package.py`
