# OMEGA ATLAS: Known Issues, Technical Debt & Risk Register

## 1. Audited Technical Debt in Existing Repository
1. **Fragmented Agent Implementations (3 Separate Registries):**
   - `src/omniverse/agents/` (`8` agency agents), `src/agents/swarm_runtime.py`, and `src/omniverse/modules/opportunities/workforce.py` evolved independently without unified RBAC tool permissions, prompt versions, or budget caps.
   - *Mitigation:* Keep legacy agents functional for backwards compatibility while routing all OMEGA ATLAS workloads through the unified `OmegaAgentOS` (`25` strict least-privilege agents).
2. **Naming Mismatches & Placeholder Directories:**
   - Named assets `"CareerHub"`, `"Candidate Truth Layer"`, `"Omega Ultra"`, and checked-in `.json` `n8n` workflows do not exist under those literal names; `CareerOSEngine` provides the career foundation, while `src/{cislunar,cuda,ebpf,hardware,neuromorphic,qpu,reversible_2085,silicon}` hold polyglot domain files without local GPU/QPU compilers.
   - *Mitigation:* Map `CareerHub` + `CandidateTruthLayer` directly atop `CareerOSEngine` and provide a schema-validated `N8nWorkflowAdapter` ready to import valid workflow JSONs safely.
3. **Host Rust Toolchain Latency (`E:` Drive 5400 RPM HDD):**
   - `rustc` toolchain lives on `E:\Users\amehr\Relocated\.rustup\...` and can exceed short timeouts on cold cache loads.
   - *Mitigation:* Already tuned cold-HDD test timeouts in `tests/test_kernel_consensus.py` (`15s` probe / `120s` compile) while keeping Python test loops fast and deterministic.
4. **In-Memory vs Persistent Production State:**
   - Several modules operate with lightweight SQLite/in-memory stores for local zero-dependency velocity.
   - *Mitigation:* Use clean SQLModel/adapter interfaces so deployments can swap `DATABASE_URL` to PostgreSQL without rewriting business logic.

## 2. Operational & Financial Security Risks
| Risk | Impact | Architectural Mitigation |
|---|---|---|
| Indirect prompt injection via external papers/web pages | Unauthorized tool calls or policy override | `UntrustedContentFirewall` strips/flags instruction patterns and forbids system prompt mutation. |
| Look-ahead / survivorship bias in quantitative backtests | False alpha / overfitting | Mandatory timestamp monotonicity assertion (`feature_ts < decision_ts < settle_ts`) inside `QuantResearchLab`. |
| Unapproved live trade or capital transfer | Monetary loss | Mandatory `SecurityGovernor` `PendingActionsQueue` gate (`GATED_PENDING_APPROVAL`). |
| Secret leakage into audit logs or UI | Credential compromise | Central `redact_secrets()` filter applied across audit logs, agent traces & command responses. |
