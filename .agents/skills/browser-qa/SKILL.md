---
name: browser-qa
description: Uses Antigravity's built-in Browser Subagent or live HTTP probe to verify OMEGA-OS Mission Control routes (/atlas, /goals, /evals, /cosmos300, /megacorp, /omega) with zero console/network errors.
---

# OMEGA-OS Live Browser QA Protocol

1. Launch uvicorn locally (never concurrently with heavy full-suite `pytest` on HDD hosts; run sequentially).
2. Walk through core routes:
   - `/atlas`: OMEGA ATLAS Command Center, 60-Workflow suite inspector, V1B Apex prompt metadata, SQL/RAG/Kernel controls
   - `/goals`: Engine 7 `OMEGA-GOALS` Obsidian Console (30D–30Y horizons, Job Scout Kanban, Skill Matrix, Net Worth Ledger, Weekly Coach critique)
   - `/evals`: 100-Case Golden Eval & OWASP Red-Team Telemetry Console
   - `/cosmos300`, `/megacorp`, `/omega`: Unified planetary dashboards
3. Assert HTTP `200` across all routes, zero browser console errors, zero unexpected HTTP `4xx/5xx` API responses, and clean HTML rendering.
4. Capture verification report under `docs/artifacts/browser-qa-report.md`.
