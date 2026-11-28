# OMEGA-OS Architecture, Security Boundaries & Scale Tradeoffs

```mermaid
flowchart TD
    UI["/atlas · /goals · /evals · MCP Server (19 Tools)"] --> API["FastAPI Control Plane (/api/v1/atlas/*)"]
    API --> SQL["Engine 1: VerifiedSQLEngine (AST Guard + mode=ro + Authorizer + RRF + SemanticCache)"]
    API --> RAG["Engine 4: HybridRAGEngine (Tenant+Dept SQL Pre-Filter -> FTS5 + Cosine RRF -> Citations / Abstain)"]
    API --> KERNEL["Engine 2: DurableAgentKernel (SQLite/Postgres Checkpoints + HITL SHA-256 Chain + HMAC Replay)"]
    API --> BRAND["Engine 5: BrandOpsEngine (Campaigns, Vendors, SLA Overruns -> HITL Queue)"]
    API --> GOALS["Engine 7: OMEGA-GOALS (30D-30Y Horizons, Job Scout, Skill Matrix, Net Worth, Weekly Coach)"]
    API --> EVAL["Engine 6: 100-Case Eval & OWASP Red-Team Harness -> docs/benchmarks/BENCHMARK_REPORT.md"]
```

## Architectural & Security Invariants
1. **Defense-in-Depth Text-to-SQL:** Every query passes AST verification (comment stripping, single `SELECT` check, forbidden keyword/catalog/table block, forced `LIMIT <= 200`) AND executes inside a read-only database handle (`PRAGMA query_only = ON`, `sqlite3` authorizer whitelist / `omega_readonly` PostgreSQL role with 5s timeout).
2. **Pre-Filtered Multi-Tenant RAG:** Tenant & department filters run in SQL **before** scoring or fusion, neutralizing indirect prompt injections as `UNTRUSTED_DATA` and scrubbing secret patterns (`sk-*`, `ghp_*`, `AKIA*`).
3. **Crash-Resumable Durable Execution:** Every node commits an idempotent `agent_steps` row before moving forward; restarting reloads committed steps and executes only pending downstream nodes (`reexecuted_steps == 0`).
4. **Honest Bottlenecks at `10,000` Concurrent Users:** Single-node SQLite/Postgres pools saturate first (mitigate via PgBouncer + read replicas), synchronous embedding bursts bottleneck request threads (mitigate via Redis Streams + worker pool), and in-process trace/SSE fan-out requires Redis Pub/Sub horizontal workers.
