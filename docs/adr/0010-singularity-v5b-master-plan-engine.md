# ADR-0010: PROJECT OMEGA V5B (`V5,000,000,000.0`) SINGULARITY MASTER PLAN & DO-EVERYTHING CONTROL PLANE

- **Status:** Accepted
- **Date:** 2026-12-02
- **Lineage:** Unifies `ADR-0002`..`ADR-0009` (`V10`..`V1B Atlas Apex`, `V2B Global Money Engine`, `V3B Omega Infinity OS`, `V4B Hacker/Dev Codex`) into one top-level planning, prompt-compilation, and execution control plane.

## Decision
Implement `src/omniverse/singularity_v5b/` (`planner.py`, `prompt_compiler.py`), CLI `singularity-v5b`, Engine `26` inside `do-everything`, FastAPI `/api/v1/singularity-v5b/*` & `/singularity-v5b`, MCP tools (`singularity_v5b_plan`, `singularity_v5b_build_everything`, `singularity_v5b_master_prompt`), MCP resource `omniverse://v5b-plan`, MCP prompt `supreme_v5b_singularity`, and workspace skill `.agents/skills/singularity-v5b-plan/SKILL.md`.

## Non-Negotiable Invariants
1. Keep **Reconciled Collected Revenue** strictly separated from **Pipeline Value**, owner draw, ARR, and paper valuation (`GLOSSARY.md`).
2. Enforce `SecurityGovernor` HITL gating for financial transfers, live orders, and external blasts.
3. Enforce `VerificationStatus` honesty on academic/career claims and `AUTHORIZED_DEFENSIVE_LAB_ONLY` across all systems/security modules.
4. Build strictly via Red-Green-Refactor TDD (`pytest` + `ruff check` + `scripts/antigravity_orchestrator.py`).
