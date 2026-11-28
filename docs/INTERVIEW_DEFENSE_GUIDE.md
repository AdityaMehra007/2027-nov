# OMEGA-OS Staff-Level Interview Defense Guide & Daily Practice Drills

## 1. Eight Architectural Questions & Precise Answers
1. **Why unify structured + lexical + vector retrieval inside SQL/pgvector instead of deploying a separate vector DB first?**  
   Eliminates cross-system dual-write synchronization failures and guarantees multi-tenant + department RBAC pre-filtering inside the exact SQL `WHERE` clause before similarity scoring, with zero extra RAM overhead on a `16 GB` laptop.
2. **How do you guarantee Text-to-SQL cannot drop tables or leak `users` / `approval_requests`?**  
   Four independent defenses: schema-minimal prompt -> strict AST verification (single `SELECT`, forbidden keywords/tables, forced `LIMIT <= 200`) -> read-only database privilege/authorizer isolation (`omega_readonly` / `mode=ro`) -> hard `5000ms` timeout.
3. **How does crash recovery prevent duplicate webhooks or vendor emails?**  
   Each node persists an immutable checkpoint keyed by unique `idempotency_key` (`run_id:step_index`), while external actions pause in HITL `WAITING_APPROVAL` and webhooks pass HMAC + DLQ idempotent checks.
4. **Why wrap `n8n` behind FastAPI rather than hitting webhooks directly?**  
   Adds mandatory HMAC signing, DLQ failure capture + replay, retry/circuit-breaker protection, and `SecurityGovernor` approval checks before external dispatch.
5. **How do you prevent RAG hallucinations on unanswerable queries?**  
   Enforces inline `[chunk_id | doc:page]` citations backed by lexical+vector overlap floors and returns explicit `INSUFFICIENT_EVIDENCE` when support is missing, tested across `25` RAG probes (`18` grounded + `7` unanswerable).
6. **Why build a native MCP Server (`19` tools)?**  
   Standardizes tool discovery and typed invocation so Google Antigravity, Claude, and Cursor share the exact audited engine APIs without duplicating glue code.
7. **How do you prevent runaway agent token spend?**  
   Pre-step budget checks (`max_steps`, `max_cost_usd` throwing `KernelBudgetExceededError`), cosine semantic caching (`0.96` threshold via `SemanticCache`), and cheap/fast vs reasoning model routing.
8. **What breaks first under `10,000` concurrent users?**  
   Single-instance DB connections (`PgBouncer` + replicas), inline embedding computation (`worker queues`), and single-process SSE fan-out (`Redis Streams`).

## 2. Six-Step FDE / Deployment Case Whiteboard Framework
1. Quantify commercial pain & baseline SLA / unit cost (`hours`, `% variance`, `₹` impact).
2. Decompose deterministic `SQL/code` (`70%`) vs LLM extraction (`20%`) vs HITL gated side-effects (`10%`).
3. Lock connectors, RBAC, secret redaction & audit chains (`prev_audit_hash -> audit_hash`).
4. Build a golden evaluation & red-team suite (`50–100` real cases) BEFORE production cutover.
5. Roll out cleanly: Week 1 Shadow -> Week 2 HITL Copilot -> Weeks 3–4 Gated Autonomy.
6. Measure realized hours saved separately from projected estimates (`realized_vs_projected_segregated`).
