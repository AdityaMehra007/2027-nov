# PROJECT OMEGA V23B — PORTABLE PATTERNS FOR BUILDING PERSISTENT AGENTS (V23,000,000,000.0-PERSISTENT-AGENTS-PATTERNS-OMNIVERSE)

## 0. CORE PERSISTENCE LAWS
1. Checkpoint every step to durable WAL storage (`reexecuted_steps == 0` on resume).
2. Fence every side effect with deterministic idempotency keys `(run_id, step_index)`.
3. Pre-filter memory/RAG strictly by `(tenant_id, namespace/department)` before ranking.
4. Pause at `GATED_PENDING_APPROVAL` before external sends, payouts, broker orders, or live deploys.
5. Keep `Reconciled Collected Revenue` separate from `Pipeline Value` and simulation models.

## 1. 12 PERSISTENT AGENT PATTERNS (`PAT-01`..`PAT-12`)
| ID | Category | Pattern | Mechanism | Invariant |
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

## 2. 6-TIER MEMORY HIERARCHY (`MEM-01`..`MEM-06`)
| ID | Tier | Scope | Backend | Isolation |
|---|---|---|---|---|
| MEM-01 | Ephemeral Turn Context | Single LLM call | In-memory prompt window | Scoped tool output redaction |
| MEM-02 | Working Run Checkpoint | Active multi-step run | SQLite/Postgres WAL | Tenant + lease token |
| MEM-03 | Session Episodic Log | Days–Months | Relational event table | `tenant_id` pre-filter |
| MEM-04 | Semantic Knowledge Base | Long-term | FTS5 BM25 + pgvector HNSW | `(tenant_id, department)` RLS |
| MEM-05 | Procedural Skill Library | Permanent | `.agents/skills/*/SKILL.md` | Versioned git review |
| MEM-06 | Immutable Audit Chain | Permanent | Append-only SHA-256 ledger | Read-only auditor role |

## 3. 6 LIFECYCLE GATES (`GATE-01`..`GATE-06`)
| ID | Stage | Check | On Failure |
|---|---|---|---|
| GATE-01 | INGEST | Validate schema & redact secrets | Reject with HTTP 400 / quarantine |
| GATE-02 | LEASE | Acquire fenced worker lease | Backoff without double execution |
| GATE-03 | BUDGET | Check step & token ceilings | Checkpoint & emit BUDGET_EXCEEDED |
| GATE-04 | HITL | Check external side-effect flag | Persist WAITING_APPROVAL |
| GATE-05 | COMMIT | Atomic WAL step + hash-chain append | Rollback & preserve prior state |
| GATE-06 | VERIFY | Run eval/test & inspect real output | Block completion claim |