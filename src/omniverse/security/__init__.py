"""NOCA-inspired security primitives for OMNIVERSE.

- Reference-only opaque credential handles (no raw secrets in configs/journals/errors).
- Windows DPAPI encrypted vault backend (`DpapiVaultBackend`).
- Fail-closed input guardrails preflight for LLM inference endpoints.
"""

from omniverse.security.dpapi_backend import DpapiVaultBackend
from omniverse.security.noca_credentials import (
    CredentialBackend,
    CredentialError,
    CredentialMetadata,
    CredentialStore,
    CredentialStoreConfig,
    InMemoryVaultBackend,
    is_valid_reference,
)
from omniverse.security.noca_guardrails import (
    GuardrailDecision,
    GuardrailsConfig,
    extract_user_text,
    preflight_input_guardrail,
    validate_guardrails_endpoint,
)

__all__ = [
    "CredentialBackend",
    "CredentialError",
    "CredentialMetadata",
    "CredentialStore",
    "CredentialStoreConfig",
    "DpapiVaultBackend",
    "GuardrailDecision",
    "GuardrailsConfig",
    "InMemoryVaultBackend",
    "extract_user_text",
    "is_valid_reference",
    "preflight_input_guardrail",
    "validate_guardrails_endpoint",
]
