# `NousResearch/hermes-agent` & `stablyai/orca` — Grounded Technical Analysis

> Inspected locally on `2026-12-22` (`--depth 1` clones, kept outside git):
> - `E:\2027 nov\hermes-agent` (`32,687` files, **MIT**, `v1.0.6`)
> - `E:\2027 nov\orca` (`49,803` files, **MIT**, `v1.4.214`)

---

## 1. `NousResearch/hermes-agent` (L05-08)

- **Identity:** Self-improving AI agent with a single messaging gateway (Telegram, Discord, Slack, WhatsApp, Signal, CLI), desktop & mobile apps, and 6 terminal backends (local, Docker, SSH, Modal, Daytona, Vercel Sandbox).
- **Stack:** Python (`>=3.11,<3.15`), `uv.lock`, `justfile`, `lefthook.yml`, `ruff.toml`, `openai==2.54.0`, `pydantic==2.14.4`, `httpx[socks]==0.28.1`, `croniter==6.2.4`.
- **Standout Engineering Patterns to Adopt in OMNIVERSE:**
  1. **Exact Dependency Pinning (`==X.Y.Z`):** Zero unreviewed version ranges (explicitly citing the `Mini Shai-Hulud` PyPI supply-chain worm hitting `mistralai 2.4.6`).
  2. **OS Trust Store (`truststore`):** Uses the OS certificate store instead of static CA bundles alone.
  3. **Pure-Python BM25 Stemming (`snowballstemmer`):** Applied at both index and query time so morphological variants match (`issues` finds `create_issue`).
  4. **Hardened XML Parsing (`defusedxml`):** Blocks XXE/entity-expansion on untrusted DOCX/XLSX/XML inputs.
  5. **Closed Learning Loop:** Periodic memory curation + FTS5 session search + self-improving `agentskills.io`-compatible skills.
  6. **Minimal Core Dependencies:** Provider-specific SDKs (`anthropic`, `firecrawl-py`, etc.) live in optional extras to shrink supply-chain blast radius.

*(Note: MIT license explicitly excludes reusing Nous Research's registered Google Cloud OAuth Client ID.)*

---

## 2. `stablyai/orca` (L05-09)

- **Identity:** Open-source parallel agentic IDE ("Bots inside your agent IDE") driving Claude Code / Codex across local machines, SSH hosts, cloud VMs, and mobile companion app.
- **Stack:** TypeScript + Electron + Vite (`electron.vite.config.ts`), `pnpm-lock.yaml`, `oxlint` + `oxfmt`, `vitest`, `ast-grep`, native addons (`native/`), mobile companion (`mobile/`).
- **Standout Engineering Patterns to Adopt in OMNIVERSE:**
  1. **Automated Static-Analysis Ratchets:** `check:max-lines-ratchet`, `check:flaky-test-pattern-ratchet`, `check:path-literal-ratchet`, `check:readme-local-links`, and `check:vague-module-name-ratchet` — preventing regressions from silently creeping in over time.
  2. **Parallel Git Worktrees:** Every autonomous worker agent runs in its own isolated git worktree so agents never clobber each other's files.
  3. **Bot Orchestration & "Needs You" Queue:** Coordinator splits work across workers, opens PRs, and surfaces blocking questions in a crisp human-attention queue (directly analogous to OMNIVERSE's `PendingActionsQueue`).
  4. **Side-by-Side Chat & Raw CLI Transcripts:** Switching seamlessly between rich UI and raw terminal without losing context.
  5. **Built-In Eval Harnesses:** Dedicated `eval:bot-automations` and `eval:bot-orchestration` configs separated from fast unit tests.

---

## 3. Top 3 High-ROI Upgrades to Borrow First

1. **Exact-pin `requirements.lock` + `defusedxml` + `truststore`** (from `hermes-agent`) → closes `L01-09` & strengthens supply-chain security.
2. **Add `snowballstemmer` BM25 stemming** (from `hermes-agent`) → noticeably boosts recall in `data/public_apis.db` FTS5 search (`weather`/`forecast`, `payments`/`payment`).
3. **Add lightweight Python ratchet scripts** (from `orca`) → check README local links, flaky test patterns, and file-size budgets inside `ci-quality.yml`.
