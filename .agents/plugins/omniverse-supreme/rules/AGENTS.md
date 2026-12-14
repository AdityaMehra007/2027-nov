# OMNIVERSE SUPREME Plugin Rules

- Always enforce `SecurityGovernor` and `PendingActionsQueue` human-in-the-loop (HITL) approvals before live financial transfers, broker executions, or external client blasts.
- Keep `Reconciled Collected Revenue` (settled cash) mathematically separate from `Pipeline Value` and paper valuation.
- Verify changes with `pytest` and `ruff check` before reporting completion.
