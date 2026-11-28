---
name: ship-prod
description: Generates deployable container & cloud configurations, exports signed offline replay bundles, verifies readiness gates via scripts/antigravity_orchestrator.py, and summarizes production deployment checklists.
---

# OMEGA-OS Production Readiness & Ship Protocol

1. Verify `docker-compose.yml` enforces host RAM limits (`postgres: 1536m`, `redis: 256m`, `n8n` optional profile).
2. Verify `infra/postgres/init.sql` (`omega_readonly` role, `5000ms` timeout, RLS policies) and `deploy/ci-omega-os.yml` are synchronized.
3. Run `python -u scripts/antigravity_orchestrator.py` to export `docs/openapi.json`, run static lint + deterministic 100-case evals + OWASP red-team + chaos probes, and emit `docs/artifacts/SHIP_READINESS_REPORT.md`.
4. Export a signed `.omega-trace.json` demo bundle under `docs/artifacts/demo_trace.omega-trace.json` so reviewers can verify step-by-step replay deterministically offline.
5. Do not push remotes or run destructive cloud commands without explicit human confirmation.
