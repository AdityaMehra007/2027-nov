---
name: swarm-subagent-orchestrator
description: Coordinates Antigravity subagents and workflows with the in-repo 25-agent OmegaAgentOS, 8-agent SupremeSwarmOrchestrator, PBFT consensus mesh, and the unified omni-stack runner across all skills, agents, and MCP tools.
---

# Swarm, Agent OS & Subagent Orchestrator

Use this skill when orchestrating parallel audits, multi-agent builds, or full-stack verification uniting:
1. Antigravity runtime primitives (`define_subagent`, `invoke_subagent`, `run_workflow`).
2. `OmegaAgentOS` (25 least-privilege agents routed via `OmniRouteEngine` and gated by `OmegaSecurityPlane`).
3. `SupremeSwarmOrchestrator` (8 autonomous forge agents across 8 global commercial corridors).

## Commands

```powershell
# Verify and run all skills, plugins, 25 AgentOS roles, 8 Swarm agents, and 36 MCP tools
python -u -m omniverse.cli omni-stack --do-everything --verify

# Inspect interactive dashboard
# GET /omni-stack  |  GET /api/v1/omni-stack/inventory
```

## Safety & Governance
- Enforce least-privilege whitelists: never grant `*` wildcard tool permissions to agents.
- Keep parallel read/audit subagents on `inherit` workspace and code-editing subagents in isolated `branch`/`share` workspaces or temporary test paths.
