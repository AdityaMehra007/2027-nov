# V23,000,000,000.0-PERSISTENT-AGENTS-PATTERNS-OMNIVERSE — PATTERNS FOR BUILDING PERSISTENT AGENTS

- **Crash Resume Proof:** `reexecuted_steps == 0` | **Audit Chain:** `True`

## 12 Persistent Agent Patterns
| ID | Category | Name | Mechanism | Invariant |
|---|---|---|---|---|
| PAT-01 | DURABILITY | Write-Ahead Checkpoint Log (WAL) | Commit each step output to SQLite/Postgres WAL before advancing | reexecuted_steps == 0 on resume |
| PAT-02 | RELIABILITY | Idempotency Key Fencing | Deterministic `(run_id, step_index)` unique constraint & replay return | Same key never executes twice |
| PAT-03 | MEMORY | Tiered Memory Hierarchy | Split ephemeral, checkpoint, episodic, semantic, procedural, and audit tiers | Bounded prompt budget with recall |
| PAT-04 | SAFETY | HITL Approval Interrupts | Persist `WAITING_APPROVAL` snapshot until human signs off | GATED_PENDING_APPROVAL default |
| PAT-05 | RESILIENCE | Circuit Breaker & DLQ Replay | Open breaker after N failures; capture payload in DLQ for replay | DLQ replay is idempotent |
| PAT-06 | COORDINATION | Lease & Optimistic Lock Fencing | Monotonic lease epoch token verified on every state write | Stale lease writes rejected |
| PAT-07 | GROUNDING | Scoped Hybrid RAG + Abstention | Pre-filter by `(tenant_id, department)` before BM25/vector rank | Abstain on insufficient evidence |
| PAT-08 | AUTONOMY | Heartbeat & Cron Wakeups | Persist wake schedule and resume cleanly on timer or event | No shell sleep loops |
| PAT-09 | FINOPS | Token & Step Budget Guardrails | Hard `max_steps` and `max_tokens` ceiling with checkpoint save | Status BUDGET_EXCEEDED on cap |
| PAT-10 | TRUTH | Reconciliation & Fact Ledger | Re-verify settled cash vs pipeline and disk timestamps before claims | Evidence before assertions |
| PAT-11 | AUDIT | Hash-Chained Event Sourcing | SHA-256 chain linking `prev_hash -> entry_hash` per mutation | verify_hash_chain() == True |
| PAT-12 | EVOLUTION | Procedural Skill Crystallization | Distill verified workflows into versioned `SKILL.md` + scripts | Skill verified with smoke test |