# ADR-0027: Agent-First Startup & Gemini Autonomous Workforce OS (V22B)

- **Status:** Accepted
- **Date:** 2026-12-21
- **Context:** The user requested building an Agent-First Startup, exploring how to deploy an autonomous workforce with Gemini, creating the biggest and most powerful prompt (`V22B > V21B`), and executing end-to-end verification.

## Decision
1. Introduce `src/omniverse/agent_startup_v22b/` containing:
   - `10` autonomous startup departments (`DEPT-01`..`DEPT-10`).
   - `12` least-privilege Gemini autonomous workforce roles (`WFR-01`..`WFR-12`) using planner/executor model tiering (`PLANNER` / `EXECUTOR` / `VERIFIER`).
   - `8` production deployment playbooks (`DEP-01`..`DEP-08`) covering `stdio` MCP, Streamable HTTP `/mcp`, Docker/Cloud Run, SQLite/Postgres WAL checkpoints, circuit breakers + DLQ replay, 100-case eval gates, token/margin FinOps, and `SecurityGovernor` HITL queues.
2. Materialize `agent_startup_v22b_suite/` (10 department playbook scripts, hash-chained SQLite WAL DB, `/agent-startup` War Room HTML, Blueprint JSON, Dossier MD, SHA-256 Manifest).
3. Export `V22B` Master Prompt pack (`OMNIVERSE_V22B_AGENT_STARTUP_PROMPT.md`, `.xml`, root `THE_SUPREME_V22B_AGENT_STARTUP_MASTER_PROMPT.md`, portable `THE_CLEAN_PORTABLE_V22B_AGENT_STARTUP_PROMPT.md`, and `V22B_AGENT_STARTUP_MANIFEST.json`) strictly exceeding `V21B`.
4. Mount `/agent-startup` and `/api/v1/agent-startup/*` in FastAPI and add workspace skill `agent-first-startup-os`.

## Invariants
- `Reconciled Collected Revenue` (`real_settled_revenue_inr = 0.0` pre-settlement) remains mathematically separate from `Pipeline Value` and `SANDBOX_SIMULATION_ONLY` projections.
- All live external actions (client outreach blasts, financial transfers, cloud deployments, broker executions) stay gated at `GATED_PENDING_APPROVAL` via `SecurityGovernor` + `PendingActionsQueue`.
- All ROI/margin scenarios are illustrative operational models (`guaranteed_returns_offered = False`).
