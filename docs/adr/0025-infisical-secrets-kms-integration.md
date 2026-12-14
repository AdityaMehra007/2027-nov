# ADR-0025: Infisical Secrets, PKI & KMS Integration (`infisical/`)

- **Status**: Accepted
- **Date**: 2026-12-14
- **Context**: OMNIVERSE previously relied solely on local `.env` files and `OmniverseSettings` defaults for webhook signing secrets (`STRIPE_WEBHOOK_SECRET`, `RAZORPAY_KEY_SECRET`, `RTGS_WEBHOOK_SECRET`), JWT/HMAC keys, and LLM API keys. As self-hosted deployments scale, centralizing secrets, PKI certificates, machine identities (Universal Auth), and rotation auditability is required without breaking offline/local resilience.

## Decision
1. **Upstream Reference Repository (`infisical/`)**:
   - Shallow-clone `https://github.com/Infisical/infisical.git` into `infisical/` and ignore it in `.gitignore` alongside existing reference repositories (`OmniRoute/`, `openclaw/`, `OpenDots/`).
2. **Self-Hosted Stack (`scripts/selfhosted_launcher.py`)**:
   - Register the `infisical` stack (`postgres:14-alpine`, `redis:7-alpine`, `infisical/infisical:latest`) with auto-generated `ENCRYPTION_KEY`, `AUTH_SECRET`, and `POSTGRES_PASSWORD`.
3. **Zero-Dependency Client & HITL Vault (`src/omniverse/core/secrets.py` + `src/omniverse/core/config.py`)**:
   - Implement `InfisicalClient` supporting Universal Auth (`POST /api/v1/auth/universal-auth/login`) with TTL-aware token caching and Raw Secrets CRUD (`/api/v3/secrets/raw`), plus `GET /api/status`.
   - Implement `OmniverseSecretVault` unifying Infisical -> `os.environ` -> defaults, redacting secret values in all listing/audit outputs, and gating production/staging/delete mutations behind `SecurityGovernor` (`PendingActionsQueue`).
   - Add `OmniverseSettings.hydrate_from_infisical()` with safe non-blocking fallback.
4. **CLI Bridge, FastAPI Routes & Console**:
   - Add `scripts/infisical_bridge.py` (`--status`, `--audit-env`, `--list-secrets`, `--json`).
   - Expose `/api/v1/infisical/*` and `/infisical` HTML console in `src/omniverse/api/routes/infisical.py`, registered in `src/omniverse/api/app.py` and `src/omniverse/nexus_hub.py`.

## Consequences
- Zero hardcoded production secrets are required in `.env`; operators can generate a self-hosted Infisical stack in one command (`python scripts/selfhosted_launcher.py generate infisical`).
- Production secret mutations cannot bypass `SecurityGovernor` HITL approval, and secret values are never persisted in plaintext inside `SecurityAuditRecord` or API responses.
- Local development and CI continue to run offline with zero external network dependencies.
