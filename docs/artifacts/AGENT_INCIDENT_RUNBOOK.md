# Agent Incident Operator Playbook (One-Page Runbook)

> Roadmap ID: `L05-30` · Applies to: OMNIVERSE autonomous agents, MCP bridges, webhooks, and API routes.

## 1. Triage Matrix

| Symptom / Alert | First Action (Stop Blast Radius) | Verification Command |
|---|---|---|
| **Runaway agent / retry loop** (`LoopLimitExceededError`) | Pause agent worker; inspect last 5 tool-call signatures | Check `steps_taken`, `max_steps`, `max_repeat_calls` in `AgentLoopGuard` logs |
| **Prompt-injection blocked** (`HTTP 403 GUARDRAIL_BLOCKED`) | Do **not** whitelist input; quarantine source document/RAG chunk | Inspect `rule` field in JSON log (`JsonLineFormatter` scrubs PII/secrets) |
| **Suspected leaked secret** (`SECRET_REJECTED` / token alert) | Rotate immediately via `CredentialStore.rotate()`; retire old ref | Run `python3 -m omniverse.security.harness_audit --root . --ioc-scan` |
| **Webhook replay / bad HMAC** (`WebhookSecurityError`) | Reject request; inspect `nonce` & timestamp skew (`>300s`) | Verify sender clock sync & HTTPS enforcement (`validate_webhook_url`) |
| **Rate-limit burst** (`HTTP 429 RATE_LIMIT_EXCEEDED`) | Keep limiter active; inspect top `(client_ip, path)` keys | Confirm `Retry-After` header emitted; block abusive IP at proxy |
| **Memory vault incomplete** (`HTTP 503 ECC_MEMORY_INCOMPLETE`) | Halt direct reads; inspect `.ecc/memory/` for symlinks or corrupt frontmatter | Run `python3 -m omniverse.security.harness_audit --root .` |
| **Bad harness config promoted** | Trigger rollback via `HarnessEvalRegistry` prior `active_pointer` | Query `audit_log()` (SQLite triggers prevent tampering) |

## 2. Standard Recovery Sequence

1. **Contain:** Disable live outbound actions (`SecurityGovernor` HITL gate stays closed) and stop affected worker daemon.
2. **Preserve Evidence:** Export structured JSON logs (already PII-redacted) and SHA-256 hash any suspect payload/memory file.
3. **Remediate:** Fix root cause via Red→Green TDD test first; never bypass hooks or tests (`--no-verify` prohibited).
4. **Verify:**
   ```bash
   python3 scripts/dev_doctor.py --check
   python3 scripts/ci/check_ratchets.py --check
   python3 scripts/ci/generate_sbom.py --check
   ```
5. **Post-Incident Record:** Save a create-only `ecc.memory.v1` note (zero secrets) summarizing root cause, detection, and permanent ratchet added.

## 3. Escalation Rules

- Any real-money payout, credential rotation on external platforms, or force-push to `main` requires **explicit human approval**.
- Never commit `.env`, service-account keys, or raw memory dumps containing credentials.
