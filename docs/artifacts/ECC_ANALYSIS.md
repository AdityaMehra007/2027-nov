# `affaan-m/ECC` — Grounded Technical Analysis & Integration Report

> Inspected locally on `2026-12-29` (`--depth 1` clone kept outside git):
> - Repo: `https://github.com/affaan-m/ECC` (formerly `everything-claude-code`)
> - Version: **`2.2.3`** · Commit: `b5aa19e` · License: **MIT** (`Copyright (c) 2026 Affaan Mustafa`)
> - Stars at inspection: `331,662` · Total tracked files: `5,270` (`1,593` files under `docs/`)
> - Core philosophy: *"Optimize the context window. Persist everything else."* (`plan -> test -> implement -> review -> verify -> remember -> improve`)

---

## 1. Verified Asset Census (`v2.2.3` / `b5aa19e`)

| Surface | Count / Status | Notes |
|---|---|---|
| Agents (`agents/*.md`) | **72** | Planning, review, build repair, security, architecture, DB, ML/RAG, multi-language reviewers |
| Skills (`skills/*/SKILL.md`) | **329** | TDD, security, research, agentic patterns, DevOps, docs, ML, memory, optimization |
| Legacy command shims (`commands/*.md`) | **99** | Entry points mapped to `.agents/workflows/` on Antigravity |
| Rules (`rules/**/*.md`) | **122** | Across 22 dirs (`angular`, `arkts`, `common`, `cpp`, `csharp`, `dart`, `fsharp`, `golang`, `java`, `kotlin`, `nuxt`, `perl`, `php`, `python`, `react`, `react-native`, `ruby`, `rust`, `swift`, `typescript`, `vue`, `web`) |
| Hooks (`hooks/`) | **10** | Includes `antigravity-hooks.json`, `codex-hooks.json`, `qoder-hooks.json`, `memory-persistence/` |
| Install modules (`manifests/install-modules.json`) | **36** | Modular manifest installer with install-state ownership tracking |
| Install profiles (`manifests/install-profiles.json`) | **7** | `minimal` (5), `opencode` (3), `core` (6), `developer` (9), `security` (7), `research` (9), `full` (36) |
| `ecc2/` (Rust alpha engine) | **Alpha** | SQLite-backed multi-session dashboard, worktree scaffolding, daemon, bounded SHA-256 `harness-eval` promotion gate |
| `pyproject.toml` (`llm-abstraction` v0.1.0) | **Alpha** | Provider-agnostic Python LLM wrapper (`anthropic>=0.120.2`, `openai>=2.34.0`) |
| `ecc-universal` npm CLI bins | **7** | `ecc`, `ecc-universal`, `ecc-install`, `ecc-memory-mcp`, `ecc-control-pane`, `ecc-plan-canvas`, `ecc-ui-canvas` |

---

## 2. Antigravity Compatibility & Collision Audit (`AdityaMehra007/2027-nov`)

### 2.1 Native Install Mapping (`docs/ANTIGRAVITY-GUIDE.md`)

| ECC Source | Antigravity Destination | Transform |
|---|---|---|
| `rules/` | `.agents/rules/` | Flattened with collision-safe names + `trigger: always_on` (common) / `trigger: glob` (language) |
| `commands/` | `.agents/workflows/` | User-invoked slash workflows |
| `skills/<name>/` | `.agents/skills/<name>/` | Agent Skills with required `SKILL.md` |
| `agents/<name>.md` | `.agents/agents/<name>.md` | Claude model tiers mapped to `flash`/`pro`; unsupported tool names stripped |

Status per ECC's Platform Support Matrix: **Experimental native plugin adapter** (`CLI 1.3.5` validates local import; authenticated native tool & `Stop` execution remain pending acceptance in real Antigravity sessions).

### 2.2 Dry-Run Matrix vs. `2027-nov`

| Target / Profile | Planned Ops | Skipped | Notes |
|---|---:|---:|---|
| `--target antigravity python typescript go rust` | `873` | `1` | Legacy language-pack compat mode |
| `--target antigravity --profile minimal` | `964` | `1` | Low-context baseline (no hook runtime); verified in disposable sandbox |
| `--target antigravity --profile core` | `1,277` | `1` | Adds `hooks-runtime` (requires `--enable-hooks` or `--no-hooks`) |
| `--target antigravity --profile full` | `1,674` | `1` | Skips `hermes-hooks`, `media-generation`, `orchestration`, `config-health` |
| `--target antigravity-home --profile core --enable-hooks` | `1,271` | `0` | Global plugin at `~/.gemini/config/plugins/ecc` |

### 2.3 Exact Collision Check

- **Only 1 colliding skill** between ECC's `329` skills and `2027-nov`'s `44` skills:
  - **`browser-qa/SKILL.md`** — ECC's installer automatically detects it as user-owned (not in `ecc-install-state.json`) and **skips overwriting it**.
- Existing `2027-nov/.agents/rules/` (5 files) and `.agents/plugins/omniverse-supreme/` have **zero name collisions**.

### 2.4 Sandbox End-to-End Verification (`--target antigravity --profile minimal`)

Verified in an isolated disposable project containing a copy of `2027-nov`'s `browser-qa/SKILL.md`:
- Installed: `122` rules, `99` workflows, `54` skills (`53` ECC + `1` preserved user-owned `browser-qa`), `72` agents.
- `node scripts/doctor.js --target antigravity` → **`Status: OK` (`checked=1, ok=1, warnings=0, errors=0`)**.
- `node scripts/list-installed.js --target antigravity` → `Profile: minimal`, `Source version: 2.2.3`.
- `node scripts/uninstall.js --target antigravity --dry-run` → `Would remove: 965` (clean, reversible, preserves user-owned files).

*(We intentionally did **not** drop `873–1,674` files directly into `2027-nov/.agents/` to avoid bloating the git repo and always-loaded context window; see Section 5 for the exact one-line install commands if desired.)*

---

## 3. Baseline Audits Run Against `2027-nov`

### 3.1 `ecc security-ioc-scan --root .`

- **Result:** **PASS** — `122` files inspected, **0** supply-chain IOC markers detected.

### 3.2 `node scripts/harness-audit.js --root .` (Baseline Before Changes)

- **Overall:** **`21/39`** (`16` checks total, `9` passing, `7` failing)
- Passing categories: `Memory Persistence` (`10/10`), `Eval Coverage` (`10/10`).
- Passing checks: `AGENTS.md`, `tests/`, `.claude/memory.md`, eval coverage, `SECURITY.md`, `.gitignore`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/ISSUE_TEMPLATE/`, `.github/dependabot.yml`.
- Failing checks:
  1. `consumer-plugin-install` (`4 pts`) — Claude-specific path `~/.claude/plugins/ecc/` (not applicable when using Antigravity natively).
  2. `consumer-project-overrides` (`3 pts`) — `.claude/` overrides (repo uses `.agents/` instead).
  3. `consumer-project-config` (`2 pts`) — root `.mcp.json`.
  4. `consumer-hook-guardrails` (`2 pts`) — `.claude/settings.json` hook guardrails.
  5. `consumer-ci-workflow` (`3 pts`) — `.github/workflows/` *(see `.agents/rules/github-workflow-scope-guardrail.md`: stored decoupled at `deploy/ci-workflow.yml` when token lacks `workflow` scope)*.
  6. `github-workflows` (`3 pts`) — same as above.
  7. `github-codeowners` (`1 pt`) — **`.github/CODEOWNERS`** *(fixed in this change)*.

---

## 4. High-ROI Patterns Adopted Into `2027-nov`

Rather than duplicating ECC's Node/Claude-specific surface, we ported its strongest harness-agnostic invariants into pure-stdlib, TDD-verified Python modules inside `src/omniverse/security/`:

1. **ECC Memory Vault (`src/omniverse/security/ecc_vault.py`)** — mirrors `docs/design/ecc-memory-vault.md` (`ecc.memory.v1`):
   - Human-readable Markdown + frontmatter files as source of truth (no model/DB/network required).
   - **Create-only writes** (never overwrites an existing memory ID; supersession via explicit `supersedes` links).
   - **`trust: "unreviewed"`** enforced on every entry (memory is context, never executable instructions).
   - **Credential & private-key shape rejection** before write (best-effort backstop matching `sk-`, `ghp_`, `github_pat_`, `AKIA`, `PEM` private keys, OpenSSH keys, etc.).
   - **Symlink rejection** on reads/writes and path-traversal containment.
   - **16 MiB bounded lexical scan** with explicit `ECC_MEMORY_INCOMPLETE` failure when truncated or when unreadable/invalid docs exist (never claims absence/uniqueness on an incomplete scan).
2. **Deterministic Harness Audit & Supply-Chain IOC Scanner (`src/omniverse/security/harness_audit.py`)** — mirrors `scripts/harness-audit.js` + `scripts/ci/scan-supply-chain-iocs.js`:
   - Zero-Node cross-platform consumer repo audit scoring Tool/Agent Coverage (recognizes both `.agents/` and `.claude/`), Context Efficiency, Quality Gates, Memory Persistence, Eval Coverage, Security Guardrails, and GitHub Integration.
   - Offline supply-chain IOC scanner for known-compromised npm package versions (matching ECC's `MALICIOUS_PACKAGE_VERSIONS` list) and lockfile/manifest hygiene.
3. **Repository Hygiene**:
   - Added `.github/CODEOWNERS` (resolves `github-codeowners` check).
   - Added decoupled CI blueprint `deploy/ci_workflows/ecc_audit.yml` alongside the existing `deploy/ci-workflow.yml` (honors `.agents/rules/github-workflow-scope-guardrail.md` — ready to move to `.github/workflows/` once `workflow` OAuth scope is granted).
4. **Live FastAPI API & Accessible Console UI**:
   - API router: `src/omniverse/api/routes/ecc_suite.py` mounted at `/api/v1/ecc` (`GET /health`, `GET /audit`, `GET /ioc-scan`, `GET /memory`, `POST /memory`, `GET /memory/{memory_id}`).
   - Interactive console UI: `src/omniverse/security/ecc_console_ui.py` mounted at `GET /ecc` (`13,558` bytes, light/dark `color-scheme`, responsive sticky table, accessible `<search>` & create-only save form).
   - Seeded initial vault document: `.ecc/memory/ecc-v2-2-3-audit.md` (`trust: "unreviewed"`).
   - Lazy PEP 562 `__init__.py` exports added for both `omniverse.security` and `omniverse.api` so lightweight routers/tools run without eager `httpx`/`sqlmodel` imports.
   - Upstream JS checks verified in scratch clone: `npm run build:opencode` exited `0`, `npm run catalog:check` matched (`72` agents, `99` commands, `329` skills).
   - Upstream Rust alpha `ecc2/` compiled and tested via `cargo test`: **`524` passed, `1` failed, `1` ignored** (`93.22s`). The sole failure (`tui::dashboard::tests::submit_pr_prompt_passes_custom_metadata_to_gh`) failed pushing refspec `main` in a test temp repo (`error: src refspec main does not match any`).
   - Global Antigravity plugin installed to `~/.gemini/config/plugins/ecc` (`--target antigravity-home --profile core --enable-hooks`, `122` rules, `54` skills, `72` agents, `ecc-memory` MCP config bound to `ECC_MEMORY_HARNESS=antigravity`). `doctor.js --target antigravity-home` returned `OK` (`0` warnings, `0` errors), and `antigravity-hook-bridge.js --mode pre-tool-use --hook pre:bash:dispatcher` verified GateGuard denial for both first-command check and destructive `rm -rf /`.

---

## 5. Optional One-Line ECC Install Commands

If you want ECC's native files installed directly (with `browser-qa/SKILL.md` automatically preserved):

```bash
# Option A: Project-local Antigravity minimal profile (no hooks, 964 files)
npx ecc-universal@2.2.3 install --profile minimal --target antigravity

# Option B: Project-local Antigravity language-pack mode (873 files)
/path/to/ECC/install.sh --target antigravity python typescript go rust

# Option C: Experimental global Antigravity plugin with lifecycle hooks (1,271 files)
/path/to/ECC/install.sh --target antigravity-home --profile core --enable-hooks

# Verify / inspect / cleanly revert
node /path/to/ECC/scripts/doctor.js --target antigravity
node /path/to/ECC/scripts/list-installed.js --target antigravity
node /path/to/ECC/scripts/uninstall.js --target antigravity --dry-run
```

> **Note on `hooks/antigravity-hooks.json`:** ECC's `PreToolUse` bootstrapper runs `node -e` with a fail-closed 3-second timeout and strict workspace-escape rejection (`decision: "deny"` if it cannot bind a trusted external runtime). Only enable `--enable-hooks` after installing the global plugin outside the workspace git repo.
>
> **Note on `ecc2`:** Treat `ecc2/` as alpha operator tooling (`cargo test` passes locally per ECC docs, not yet GA). Its bounded SHA-256 `harness-eval` promotion gate is a strong future pattern to pair with OMNIVERSE's 100-Case Golden Eval Suite.
