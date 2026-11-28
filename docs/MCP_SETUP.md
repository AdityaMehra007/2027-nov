# OMEGA-OS / OMEGA ATLAS Native MCP Setup Guide

Connect **Google Antigravity**, **Claude Desktop**, or **Cursor** directly to your local OMEGA-OS MCP Server (`src/omniverse/mcp/server.py`, exposing **19 tools** including Verified Read-Only SQL, Hybrid RAG, Durable Kernel Dispatch, BrandOps Audits, 100-Case Eval/Red-Team, 60 n8n Automations, and Engine 7 `OMEGA-GOALS`).

## Drop-in `mcp_config.json` Snippet

Replace `E:/2027 nov` with your absolute local workspace path if different:

```json
{
  "mcpServers": {
    "omega-os": {
      "command": "python",
      "args": ["-u", "-m", "omniverse.mcp.server"],
      "cwd": "E:/2027 nov",
      "env": {
        "PYTHONPATH": "E:/2027 nov/src"
      }
    }
  }
}
```

## Available MCP Tool Families (`19` Tools)
- **Core & Aether:** `generate_growth_kit`, `get_system_status`, `evaluate_resilience_risk`
- **OMEGA ATLAS Command, Fabric & Prompts:** `atlas_command_status`, `atlas_ask`, `atlas_dev_universe_search`, `atlas_build_everything`, `atlas_life_300`, `atlas_bangalore_sovereign`, `atlas_automations_build`, `atlas_apex_billion_prompt`
- **BBA Proof-of-Work Suite:** `bba_build_everything`, `bba_company_battle_brief`, `bba_past_present_future_prompt`
- **Level-10 & OMEGA-GOALS (`Engine 7`):** `omega_verified_sql`, `omega_hybrid_rag`, `omega_dispatch_run`, `omega_brandops_audit`, `omega_eval_redteam`, `omega_goals_overview`, `omega_goals_scout_jobs`, `omega_goals_weekly_review`
