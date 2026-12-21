# ADR-0028: Patterns for Building Persistent Agents OS (V23B)

- **Status:** Accepted
- **Date:** 2026-12-21
- **Context:** The user requested canonical patterns for building persistent agents, the biggest and most powerful prompt (`V23B > V22B`), and full runnable verification.

## Decision
1. Implement `src/omniverse/persistent_agents_v23b/` modeling:
   - `12` persistent agent patterns (`PAT-01`..`PAT-12`).
   - `6` memory tiers (`MEM-01`..`MEM-06`) from ephemeral turn context through immutable SHA-256 hash-chained audit logs.
   - `6` lifecycle & governance gates (`GATE-01`..`GATE-06`).
2. Provide a real SQLite WAL crash-resumable runner proving mid-run crash recovery (`reexecuted_steps == 0`), idempotency key deduplication, tenant-isolated episodic memory recall, and hash-chain verification.
3. Materialize `persistent_agents_v23b_suite/` (`12` pattern modules, WAL DB, Blueprint JSON, Dossier MD, `/persistent-agents` War Room HTML, SHA-256 Manifest).
4. Export `V23B` Master Prompt pack strictly exceeding `V22B` in Markdown and validated XML.
5. Mount `/persistent-agents` and `/api/v1/persistent-agents/*` in FastAPI and register skill `persistent-agents-os` (`#44`).

## Invariants
- Keep `Reconciled Collected Revenue` separate from `Pipeline Value` and simulation forecasts (`real_settled_revenue_inr = 0.0`).
- Gate external side effects behind `SecurityGovernor` + `PendingActionsQueue` (`GATED_PENDING_APPROVAL`).
