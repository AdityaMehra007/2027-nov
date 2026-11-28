# 0008. OMEGA-OS Level-10 Hardening, 100-Case Eval Gate & OMEGA-GOALS (`Engine 7`)

- **Status**: Accepted
- **Date**: 2026-11-28
- **Deciders**: OmniVerse Architecture Council

## Context

Following `ADR-0006` (`src/omniverse/omega_atlas/`) and `ADR-0007` (`src/omniverse/bba_portfolio/`), the OMEGA-OS Master Blueprint & Level-10 Expansion specifies production distributed-systems, AppSec, evaluation, and personal goal/career execution primitives:
- AST-verified read-only Text-to-SQL (`omega_readonly`, `LIMIT <= 200`, non-SELECT / secret-table blocking) and Hybrid Lexical + Vector RRF Search.
- RBAC-pre-filtered Citation-Grounded Hybrid RAG with `[chunk_id | doc:page]` grounding and `INSUFFICIENT_EVIDENCE` abstention.
- Crash-resumable multi-agent step checkpointing (`agent_runs`, `agent_steps`), HITL `WAITING_APPROVAL` SHA-256 audit hash chaining, distributed trace waterfall, HMAC-signed `.omega-trace.json` Time-Travel Replay bundles, and versioned YAML Prompt Registry A/B comparison.
- BrandOps Enterprise Activation Audit pack (`campaigns`, `vendors`, `sla_incidents`).
- 100-Case Deterministic Golden Eval + OWASP LLM Top 10 Red-Team Harness (`BENCHMARK_REPORT.md` failing loudly on any `<100%` safety invariant).
- Engine 7 (`OMEGA-GOALS`): 30D–30Y horizon goal tracking, ethical public Job Scout, Interview Debriefs, Net-Worth & Shield Ledger, Brutally Honest Weekly Coach with Kill-Switch alerts, `/goals` UI Console, and Verified `CV-A/B/C` + 12-Week Sprint pack.

## Decision

1. **Preserve Working Systems (`AGENTS.md` compliance):** Extend `src/omniverse/omega_atlas/` cleanly rather than replacing existing `Omniverse` routes, `17` `do-everything` engines, `60` n8n workflows, `300` daily-life playbooks, `V1,000,000,000.0` Apex prompt, or `bba_portfolio_suite/`.
2. **Dual-Target Persistence:** Ship complete PostgreSQL 16 + `pgvector` + `omega_readonly` + RLS DDL in `infra/postgres/init.sql` alongside 16 GB-RAM-capped `docker-compose.yml` containers (`postgres`, `redis`, optional `--profile n8n`), while executing all Python engines deterministically over SQLite (`mode=ro` URI + `set_authorizer` hooks) and reusing `src/pycontrolplane/ai_gateway/semantic_cache.py` so every API, CLI, test, and MCP flow runs reliably on local Windows/CI environments without external Docker/pip blockers.
3. **Repository CI Guardrail Compliance:** Publish CI/CD & Safety Eval Gate YAML in `deploy/ci-omega-os.yml` rather than modifying `.github/workflows/`.
4. **Antigravity Open Agent Skills:** Add the 6 execution/verification skills (`build-phase`, `eval-and-redteam`, `browser-qa`, `chaos-test`, `security-audit`, `ship-prod`) under `.agents/skills/`.
