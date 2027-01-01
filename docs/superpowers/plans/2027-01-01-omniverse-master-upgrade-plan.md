# OMNIVERSE Master Upgrade Plan (2027 Wave 1–5)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Execute the highest-ROI cross-cutting upgrades across `GLOBAL_300_MASTER_ROADMAP.md` (`L01`–`L10`), `HERMES_AND_ORCA_ANALYSIS.md`, and `ECC_ANALYSIS.md` with zero merge conflicts against PR #11 (`feat/ecc-integration`).

**Architecture:** Place all new pure-stdlib hardening primitives under `src/omniverse/hardening/` (keeping `src/omniverse/security/__init__.py` untouched to avoid merge conflicts with PR #11), add standalone CLI tooling under `scripts/dev_doctor.py` and `scripts/ci/`, add workspace hygiene configs (`.editorconfig`, `.vscode/settings.json`), and synchronize verified status flips into `docs/artifacts/GLOBAL_300_MASTER_ROADMAP.md` and `docs/artifacts/global_300_roadmap.json`.

**Tech Stack:** Python 3.11+ stdlib (`ast`, `dataclasses`, `hashlib`, `hmac`, `importlib.metadata`, `json`, `logging`, `pathlib`, `re`, `sqlite3`, `tomllib`, `urllib.parse`), `pytest`, `ruff`.

**Spec:** Grounded in `docs/artifacts/GLOBAL_300_MASTER_ROADMAP.md`, `docs/artifacts/HERMES_AND_ORCA_ANALYSIS.md`, and `PR #11` (`feat/ecc-integration`).

## Global Constraints

- Zero third-party runtime dependencies in `src/omniverse/hardening/`, `scripts/dev_doctor.py`, `scripts/ci/check_ratchets.py`, and `scripts/ci/generate_sbom.py`.
- All timestamps in UTC ISO-8601 (`datetime.now(UTC).isoformat()`).
- All file paths handled via `pathlib.Path` (Windows + Linux parity).
- All executable scripts reconfigure stdout UTF-8 safely and support `--check` non-interactive mode (per `.agents/rules/cli-non-interactive-check-guardrail.md` and `windows-powershell-guardrails.md`).
- Never touch `.github/workflows/` (per `.agents/rules/github-workflow-scope-guardrail.md`).
- Zero silent `except Exception: pass` blocks (use narrow exceptions or `contextlib.suppress`).
- Zero edits to files owned by PR #11 (`ecc_vault.py`, `harness_audit.py`, `ecc_suite.py`, `ecc_console_ui.py`, `security/__init__.py`, `api/__init__.py`, `api/app.py`, `ECC_ANALYSIS.md`, `CODEOWNERS`).

## Review Focus

1. **Credit-card / Aadhaar false positives in PII redaction**: Luhn check must guard card redaction so random 16-digit commit hashes or timestamps are not mangled; test valid vs invalid Luhn numbers.
2. **Webhook replay window & clock skew**: Reject timestamps older than `max_skew_seconds` (default 300s) *and* future timestamps beyond skew, plus reject duplicate nonces in-window using `hmac.compare_digest` (constant-time).
3. **Immutable SQLite triggers in `harness_eval`**: Attempted `UPDATE`/`DELETE` on `candidates`, `evaluations`, and `audit_events` must raise `sqlite3.IntegrityError`, and failed health assertions must atomically roll back the active pointer.
4. **Windows/Linux path parity & broken links in `check_ratchets.py`**: Ignore external URLs (`http://`, `https://`, `mailto:`, `#anchors`) and `file:///` links while accurately validating relative repo links.
5. **SBOM determinism & `--check` flag**: Output sorted components with `bomFormat: "CycloneDX"` and `specVersion: "1.5"`, no volatile timestamps breaking deterministic digest checks.

---

## Wave Overview (Biggest Plan Across All 10 Levels)

| Wave | Scope | Roadmap IDs | Status in This Execution |
|---|---|---|---|
| **Wave 1** | Foundations, Hygiene, Doctor & Static Ratchets | `L01-10`, `L01-12`, `L01-14`, `L01-20`, `L02-17`, Orca ratchets | **Build & Verify Now** |
| **Wave 2** | PII Redaction, Webhook Security, Immutable Eval Gate & CycloneDX SBOM | `L03-16`, `L03-20`, `L03-21`, `L03-29`, ECC `ecc2` `harness-eval` | **Build & Verify Now** |
| **Wave 3** | TDD Suites, Verification & Roadmap Sync | `L01-21`/`L01-23`/`L02-25`/`L02-26`/`L03-15`/`L03-26`/`L05-08`/`L05-09` audit sync | **Build & Verify Now** |
| **Wave 4** | Lockfile Pinning, BM25 Stemming, Live Middleware Wiring, Container Isolation | `L01-09`, `L03-12`, `L03-18`, `L03-19`, `L03-24`, `L04` FTS5 stemming | Queued (post-PR #11/#12) |
| **Wave 5** | Cloud Deploy, Branch Protection, Cosign Signing, Revenue & Legacy | `L02-08`, `L02-22`, `L03-17`, `L08`, `L09`, `L10` | Queued (requires user OAuth/cloud creds) |

---

### Task 1: Workspace Hygiene (`.editorconfig`, `.vscode/settings.json`)
- Create: `.editorconfig`, `.vscode/settings.json`
- Verify JSON validity with `python3 -m json.tool .vscode/settings.json`.

### Task 2: Dev Environment Doctor (`scripts/dev_doctor.py`)
- Create: `scripts/dev_doctor.py`
- Interfaces: `run_doctor(repo_root: Path) -> dict[str, object]`, CLI supports `--check` and `--format {text,json}`.
- Checks Python, Node, Git, `gh`, Go, Rust/Cargo, Docker, `ruff`, `pytest`, RAM/disk headroom, and key repo files.
- Test: `tests/test_dev_doctor_and_ratchets.py`.

### Task 3: Static-Analysis Ratchets (`scripts/ci/check_ratchets.py`)
- Create: `scripts/ci/check_ratchets.py`
- Interfaces: `check_local_markdown_links(root, files)`, `check_flaky_test_patterns(root, paths)`, `check_silent_except_pass(paths)`, `check_max_lines(paths, max_lines)`.
- CLI supports `--check` and `--format {text,json}`.
- Test: `tests/test_dev_doctor_and_ratchets.py`.

### Task 4: PII & Secret Redaction Filter (`src/omniverse/hardening/pii_redactor.py`)
- Create: `src/omniverse/hardening/__init__.py`, `src/omniverse/hardening/pii_redactor.py`
- Interfaces: `RedactionResult`, `redact_text(text: str) -> RedactionResult`, `redact_payload(obj: Any) -> Any`, `is_luhn_valid(digits: str) -> bool`.
- Test: `tests/test_pii_redactor.py`.

### Task 5: Webhook HTTPS + HMAC-SHA256 + Replay-Nonce Verifier (`src/omniverse/hardening/webhook_verifier.py`)
- Create: `src/omniverse/hardening/webhook_verifier.py`
- Interfaces: `WebhookSecurityError`, `ReplayNonceStore`, `validate_webhook_url(url, allow_loopback_http=False)`, `sign_webhook_payload(secret, timestamp, nonce, body)`, `verify_webhook_request(...)`.
- Test: `tests/test_webhook_verifier.py`.

### Task 6: Bounded SHA-256 Harness Eval Promotion Gate (`src/omniverse/hardening/harness_eval.py`)
- Create: `src/omniverse/hardening/harness_eval.py`
- Interfaces: `canonical_digest(config)`, `EvaluationGateResult`, `HarnessEvalRegistry(db_path)` with `record_candidate`, `activate_initial`, `evaluate_and_promote`, `audit_log`.
- SQLite `BEFORE UPDATE`/`BEFORE DELETE` triggers enforce append-only immutability on `candidates`, `evaluations`, and `audit_events`.
- Test: `tests/test_harness_eval_gate.py`.

### Task 7: Structured JSON-Lines Logging (`src/omniverse/hardening/structured_logging.py`)
- Create: `src/omniverse/hardening/structured_logging.py`
- Interfaces: `JsonLineFormatter(redact_pii: bool = True)`, `configure_structured_logging(level: int = logging.INFO)`.
- Test: `tests/test_structured_logging_and_sbom.py`.

### Task 8: Deterministic CycloneDX 1.5 SBOM Generator (`scripts/ci/generate_sbom.py`)
- Create: `scripts/ci/generate_sbom.py`
- Interfaces: `generate_cyclonedx_sbom(repo_root: Path, include_installed: bool = True) -> dict[str, object]`.
- CLI supports `--output`, `--check`, `--no-installed`.
- Test: `tests/test_structured_logging_and_sbom.py`.

### Task 9: Roadmap Sync (`docs/artifacts/GLOBAL_300_MASTER_ROADMAP.md` & `global_300_roadmap.json`)
- Update only genuinely verified items with exact file evidence and recompute level counts deterministically via Python.

### Task 10: Full Verification & PR #12
- Run `pytest --noconftest` on all new test files, `ruff check` on all new Python files, `scripts/dev_doctor.py --check`, `scripts/ci/check_ratchets.py --check`, `scripts/ci/generate_sbom.py --check`.
- Commit on `feat/master-upgrade-wave1-3`, push, open PR #12, bookmark URL artifact.
