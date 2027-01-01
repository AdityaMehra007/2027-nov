"""Pure-stdlib hardening primitives for OMNIVERSE.

- `pii_redactor`: PII & secret redaction for logs and LLM prompts (L03-29).
- `webhook_verifier`: HTTPS-only URL checks, HMAC-SHA256 signing, and replay-nonce defense (L03-20, L03-21).
- `harness_eval`: Immutable SQLite SHA-256 harness evaluation & promotion gate (ECC2 pattern).
- `structured_logging`: UTC ISO-8601 JSON-lines log formatter with optional PII redaction (L01-20).
"""

from omniverse.hardening.harness_eval import (
    EvaluationGateResult,
    HarnessEvalRegistry,
    canonical_digest,
)
from omniverse.hardening.pii_redactor import (
    RedactionResult,
    is_luhn_valid,
    redact_payload,
    redact_text,
)
from omniverse.hardening.structured_logging import (
    JsonLineFormatter,
    configure_structured_logging,
)
from omniverse.hardening.webhook_verifier import (
    ReplayNonceStore,
    WebhookSecurityError,
    sign_webhook_payload,
    validate_webhook_url,
    verify_webhook_request,
)

__all__ = [
    "EvaluationGateResult",
    "HarnessEvalRegistry",
    "JsonLineFormatter",
    "RedactionResult",
    "ReplayNonceStore",
    "WebhookSecurityError",
    "canonical_digest",
    "configure_structured_logging",
    "is_luhn_valid",
    "redact_payload",
    "redact_text",
    "sign_webhook_payload",
    "validate_webhook_url",
    "verify_webhook_request",
]
