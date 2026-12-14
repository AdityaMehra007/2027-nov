---
name: singularity-v5b-plan
description: Operates PROJECT OMEGA V5B (V5,000,000,000.0): Master Execution Plan (12 phases, 7 horizons, 13-crown lineage), War Room SQLite/HTML builder, and unified V5B Master Prompt compiler.
---

# PROJECT OMEGA V5B (`V5,000,000,000.0`) Singularity Master Plan

Use this skill whenever the user asks for a complete end-to-end master plan across all OMNIVERSE engines (`V1B`..`V5B`), multi-horizon roadmaps (`Today -> Year 30`), unified prompt compilation, or top-level system-wide orchestration.

## Commands

```powershell
# Materialize V5B Master Execution Plan DB/HTML/Manifest & export V5B Master Prompt (>1 MB MD & XML)
python -u -m omniverse.cli singularity-v5b --build-everything --export-prompt --verify
```

## API & MCP Interfaces
- **HTTP JSON & War Room:** `/api/v1/singularity-v5b/plan`, `/api/v1/singularity-v5b/build-everything`, `/api/v1/singularity-v5b/prompt`, `/singularity-v5b`
- **MCP Tools:** `singularity_v5b_plan`, `singularity_v5b_build_everything`, `singularity_v5b_master_prompt`
- **MCP Resource & Prompt:** `omniverse://v5b-plan` · `supreme_v5b_singularity`
