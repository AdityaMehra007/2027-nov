---
name: build-phase
description: Executes a single OMEGA-OS engineering phase with spec artifact, vertical-slice implementation, automated tests, self-healing verification loop, and clean commit verification.
---

# OMEGA-OS Phase Execution Protocol

When invoked for Phase N:

## Step 1: Architecture Plan Artifact (Before Writing Code)
1. Inspect existing repository state, git status, `AGENTS.md`, `GLOSSARY.md`, `docs/adr/`, and prior artifacts in `docs/artifacts/`.
2. Write `docs/artifacts/phase-N-plan.md` specifying:
   - Exact files to create or modify
   - Database DDL / migration changes & OpenAPI schema contracts
   - Failure modes, security boundaries, & edge cases
   - Exact verification commands to run

## Step 2: Vertical-Slice Implementation (TDD First)
1. Write failing Red-phase unit & integration tests alongside every module before writing implementation code.
2. Implement persistence/DDL cleanly, then core engines under `src/omniverse/omega_atlas/`, then FastAPI routes/MCP tools/CLI, then Web UI views.

## Step 3: Autonomous Self-Healing Verification Loop
Run all applicable checks in terminal:
1. `python -u -m ruff check src/omniverse tests/`
2. `python -u -m pytest -v`
3. Live verification (`scripts/antigravity_orchestrator.py` and solo FastAPI HTTP probe on port `8019`)

If any check fails, inspect the traceback, diagnose the root cause without weakening assertions, patch cleanly, and re-run until 100% green.

## Step 4: Walkthrough Artifact
Write `docs/artifacts/phase-N-walkthrough.md` containing observed command outputs, exact pass counts, architectural tradeoffs, and any known host limitations.
