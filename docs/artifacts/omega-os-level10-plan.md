# Phase Plan: OMEGA-OS Level-10 Architecture & Engine 7 (`OMEGA-GOALS`)

**Date:** 2026-11-28  
**Branch Strategy:** Additive modular integration in `src/omniverse/omega_atlas/` keeping all existing `1,062+` unit tests green.

---

## 1. Entity Relationship Architecture (`22` PostgreSQL / SQLite Tables)

### Core Control Plane & 6 Engines (`15` Tables)
| Table | Purpose | Security / Index Constraint |
|---|---|---|
| `tenants` | Multi-tenant isolation root | Primary RLS anchor (`tenant_id`) |
| `users` | RBAC identities (`ADMIN`, `OPERATOR`, `ANALYST`, `VIEWER`) | **Revoked** from `omega_readonly` |
| `companies` | 1,000–4,500+ company intelligence records | GIN `search_tsv` + HNSW `vector_cosine_ops` + `SELECT` grant to `omega_readonly` |
| `documents` | Uploaded PDF/MD/TXT/CSV sources per `(tenant_id, department)` | SHA-256 dedupe + tenant/dept RBAC |
| `document_chunks` | Indexed passages (`chunk_index`, `page_number`, `embedding`) | Pre-filtered strictly on `(tenant_id, department)` BEFORE scoring |
| `semantic_cache_entries` | Cosine semantic cache tracking (`threshold >= 0.96`) | Tenant-scoped TTL cache |
| `agent_runs` | Durable orchestrator state (`step_count`, `max_steps`, `total_cost_usd`, `max_cost_usd`) | Budget & step circuit breakers; `SELECT` grant to `omega_readonly` |
| `agent_steps` | Immutable per-node checkpoint (`parent_step_id`, `prompt_version`, `idempotency_key`) | Crash-resumable skip of completed steps |
| `trace_spans` | Distributed waterfall spans (`trace_id`, `parent_span_id`, `start_ms`, `duration_ms`) | End-to-end latency profiling |
| `approval_requests` | HITL `WAITING_APPROVAL` + tamper-evident `prev_audit_hash -> audit_hash` chain | **Revoked** from `omega_readonly`; verified via `/audit/verify-chain` |
| `n8n_workflows` | Workflow catalog & circuit breaker (`CLOSED/OPEN/HALF_OPEN`) | **Revoked** from `omega_readonly` |
| `webhook_deliveries` | Idempotent delivery & Dead-Letter Queue (`DLQ`, `REPLAYED`) | **Revoked** from `omega_readonly` |
| `campaigns` | BrandOps client/brand activations (`budget_inr`, `spent_inr`, `sla_tier`) | `SELECT` grant to `omega_readonly` |
| `vendors` | Vendor SLA, deliverable status & quoted vs actual INR variance | `SELECT` grant to `omega_readonly` |
| `sla_incidents` / `eval_runs` | Escalated SLA breaches & programmatic 100-case benchmark audit logs | `SELECT` grant to `omega_readonly` |

### Engine 7: `OMEGA-GOALS` Personal Career, Job-Scout & Wealth OS (`7` Tables)
| Table | Purpose | Key Invariant |
|---|---|---|
| `goal_horizons` | Multi-horizon targets (`30D`, `90D`, `1Y`, `3Y`, `5Y`, `10Y`, `30Y`) across `6` pillars | Explicit units, deadlines & progress |
| `weekly_kpis` | Weekly execution log (`unaided_code_hours`, `sql_dsa_solved`, `github_commits`, `outreach`, `interviews`, `savings_rate_pct`) | Feeds Coach & Kill-Switch triggers |
| `job_opportunities` | Curated/live-fetched jobs scored `0..100` vs verified `skill_matrix` | Never fabricates salary (`"Not published"` default) |
| `interview_debriefs` | Post-interview questions, weakness exposed & remediation SLA | 48-hour patch tracking |
| `skill_matrix` | Stages `1..4` proficiency vs unaided proof repo URL | Anti-vibe-coding guardrail |
| `net_worth_snapshots` | Cash vs liquid investments vs debt (`illiquid ESOPs = ₹0`) | Explicit non-guarantee disclaimer |
| `weekly_coach_reviews` | Sunday critique + Day-45 / Day-75 / Vibe-Code / Wealth Drift alerts | Unvarnished adherence scoring |

---

## 2. Security Boundaries & Hardware Guardrails
- **Read-Only SQL Boundary:** `sqlglot`/AST single-SELECT verifier + forced `LIMIT <= 200` + blocked system catalogs + read-only SQLite `mode=ro` + `set_authorizer` whitelist (mirrors PostgreSQL `omega_readonly` 5s timeout).
- **16 GB RAM Host Protection:** Default Docker stack reserves `1536m` Postgres + `256m` Redis (`< 1.8 GB`); zero heavy local LLMs.
- **Zero Secrets & Guardrails:** `$env.*` references only; CI workflow template stored in `deploy/ci-omega-os.yml` per `.agents/rules/github-workflow-scope-guardrail.md`.

---

## 3. Exact Verification Commands
1. `python -u -m ruff check src/omniverse/omega_atlas tests/test_omega_os_level10_engines.py tests/test_omega_atlas_goals_engine.py`
2. `python -u -m pytest tests/test_omega_os_level10_engines.py tests/test_omega_atlas_goals_engine.py tests/test_mcp.py tests/test_cli_do_everything.py -v --tb=short`
3. `python -u scripts/antigravity_orchestrator.py`
4. `python -u -m omniverse.cli omega-atlas --level10 --evals --goals --export-career-pack --verify`
5. `python -u -m omniverse.cli do-everything`
6. Solo `verify_fastapi_live.py` probe on FastAPI port `8019`
7. Full repository `python -u -m pytest -q --tb=short`
