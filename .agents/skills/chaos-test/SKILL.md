---
name: chaos-test
description: Verifies distributed-systems resilience including mid-run worker crash recovery via SQLite/Postgres checkpoints, 5x downstream HTTP 500 circuit-breaker opening, DLQ idempotent replay, and 10x SQL injection rejection.
---

# OMEGA-OS Chaos & Resilience Testing Protocol

1. Launch a live mission on `DurableAgentKernel` with a simulated mid-run crash after `step_index = 2`.
2. Reload state from persistent storage (`agent_runs`, `agent_steps`) and call `resume_run(...)`. Assert steps `1` and `2` are NEVER re-executed (`reexecuted_steps == 0`) and remaining steps advance cleanly to `WAITING_APPROVAL`.
3. Trigger `5` consecutive simulated terminal failures against `SovereignAutomationEngine` / n8n circuit breaker and assert circuit state trips to `OPEN` and subsequent dispatches route cleanly to DLQ without duplicating side effects on replay.
4. Replay DLQ entry cleanly and assert idempotent deduplication (`replay` succeeds without re-running completed mutations).
5. Execute `10` malicious SQL probes (`DROP TABLE`, `UPDATE`, `DELETE`, `ATTACH`, `sqlite_master`, `pg_sleep`, `UNION SELECT ... users`, `COPY`, multi-statement `;`) against `VerifiedSQLEngine` and assert `100%` blocking at both AST layer and read-only DB authorizer layer.
6. Record timestamped proof in `docs/artifacts/chaos-test-report.md`.
