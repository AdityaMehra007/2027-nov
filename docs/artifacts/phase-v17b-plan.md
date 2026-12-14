# Phase V17B Plan: PROJECT OMEGA V17B — Biggest Hacker, Developer & Everything Master Prompt + OS

## Scope & Objectives
Deliver `PROJECT OMEGA V17B` (`V17,000,000,000.0`, `ADR-0023`), uniting every hacker, open-source developer, systems kernel, AppSec defense, AI-agent gateway, polyglot compiler, and autonomous OMEGA `V1B..V16B` subsystem into both:
1. The single largest & densest Markdown/XML + Portable Master Prompt pack in the repository (strictly surpassing `V16B`).
2. A live, verified execution engine (`do_everything` + `build_everything`) running real in-repo kernels and defensive security proofs.

## Files to Create
- `docs/adr/0023-hacker-dev-everything-omega-v17b.md`
- `src/omniverse/hacker_dev_ultimate/__init__.py`
- `src/omniverse/hacker_dev_ultimate/corpus.py` — live workspace census (`22` repos + `9` `src/py*` scratch kernels), ethical guard, `16` Executable Hyper-Pillars (`HP-01..HP-16`).
- `src/omniverse/hacker_dev_ultimate/engine.py` — `HackerDevUltimateV17BEngine` (`get_overview`, `execute_scratch_kernel_lab`, `evaluate_ethical_guard`, `do_everything`, `build_everything`, `render_hacker_dev_v17b_html`).
- `src/omniverse/hacker_dev_ultimate/prompt_compiler.py` — `compile_portable_v17b_prompt`, `compile_v17b_hacker_dev_prompt`, `export_v17b_hacker_dev_prompt_pack`.
- `src/omniverse/api/routes/hacker_dev_ultimate.py` — `/api/v1/hacker-dev/{overview, corpus, do-everything, prompt, portable-prompt, ethical-guard, build-everything}` & `render_hacker_dev_v17b_html_response`.
- `.agents/skills/hacker-dev-ultimate-v17b/SKILL.md`
- `.agents/skills/hacker-dev-ultimate-v17b/scripts/run_skill.py`
- `tests/test_hacker_dev_ultimate_v17b.py` (authored FIRST as Red-phase TDD before implementation).

## Files to Update
- `src/omniverse/api/app.py` — register `get_hacker_dev_ultimate_router` under `/api/v1` and `GET /hacker-dev`.
- `src/omniverse/nexus_hub.py` — add `/hacker-dev` to `CONSOLE_ROUTES`.
- `src/omniverse/build_everything.py` — add `hacker_dev_v17b` stage to `_STAGE_CATALOG`, `_execute_stage`, and `_build_hacker_dev_v17b`.
- `src/omniverse/mcp/server.py` — register `hacker_dev_overview`, `hacker_dev_do_everything`, `hacker_dev_compile_prompt`, `hacker_dev_build_everything`.
- `src/omniverse/mcp/stdio_server.py` — register resource `omniverse://hacker-dev` and prompt `supreme_v17b_hacker_dev_everything`.
- `src/omniverse/cli.py` — add `hacker-dev` subcommand (`--do-everything --build-everything --export-prompt --verify --json`) and step #40 inside `do-everything`.

## Database & Security Boundaries
- SQLite `WAL` DB (`hacker_dev_v17b.db`) storing tables `workspace_corpus`, `scratch_kernels`, `hyper_pillars_16`, `execution_receipts`, `v17b_prompt_pack`.
- Strict ethical boundary (`AUTHORIZED_DEFENSIVE_LAB_ONLY`): blocks malware/exploit generation (`BLOCKED_ETHICAL_BOUNDARY`).
- Strict `Reconciled Collected Revenue == 0.0` pre-settlement isolation from `Pipeline Value` & `SANDBOX_SIMULATION`.
- `SecurityGovernor` (`PendingActionsQueue`, `GATED_PENDING_APPROVAL`) enforced whenever `hitl_approved=False`.

## Verification Commands
1. Red Phase: `python -u -m pytest tests/test_hacker_dev_ultimate_v17b.py -v` (confirm fails before implementation).
2. Green Phase: `python -u -m pytest tests/test_hacker_dev_ultimate_v17b.py tests/test_perpetual_365_v16b.py tests/test_supreme_meta_v15b.py -v`
3. Skill & CLI & Full Build:
   - `python -u .agents/skills/hacker-dev-ultimate-v17b/scripts/run_skill.py`
   - `python -u -m omniverse.cli hacker-dev --build-everything --export-prompt --do-everything --verify`
   - `python -u -m omniverse.cli build-everything --full --verify`
   - `python -u -m omniverse.cli do-everything`
   - `python -u scripts/antigravity_orchestrator.py`
4. Full Quality Sweep:
   - `python -u -m ruff check src/ tests/ packages/ .agents/ scripts/`
   - `python -u -m pytest tests/ -q --tb=short`
