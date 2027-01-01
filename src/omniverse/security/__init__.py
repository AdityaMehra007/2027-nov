"""Security primitives for OMNIVERSE (NOCA + ECC patterns).

- Reference-only opaque credential handles (no raw secrets in configs/journals/errors).
- Windows DPAPI encrypted vault backend (`DpapiVaultBackend`).
- Fail-closed input guardrails preflight for LLM inference endpoints.
- ECC v1-compatible create-only Markdown memory vault (`ecc_vault`).
- Deterministic harness audit & supply-chain IOC scanner (`harness_audit`).

Uses PEP 562 lazy imports so pure-stdlib submodules (`ecc_vault`, `harness_audit`)
remain importable without third-party dependencies such as `httpx`.
"""

from __future__ import annotations

from importlib import import_module
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from omniverse.security.dpapi_backend import DpapiVaultBackend
    from omniverse.security.ecc_vault import (
        ECC_MEMORY_INCOMPLETE,
        MEMORY_SCHEMA_VERSION,
        MemoryDocument,
        MemoryIncompleteError,
        MemorySearchResult,
        MemorySecretError,
        MemoryVault,
        MemoryVaultError,
    )
    from omniverse.security.harness_audit import (
        AuditCheck,
        HarnessAuditReport,
        IocFinding,
        IocScanResult,
        audit_repository,
        load_ioc_database,
        scan_supply_chain_iocs,
    )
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

_EXPORTS: dict[str, tuple[str, str]] = {
    "DpapiVaultBackend": ("omniverse.security.dpapi_backend", "DpapiVaultBackend"),
    "CredentialBackend": ("omniverse.security.noca_credentials", "CredentialBackend"),
    "CredentialError": ("omniverse.security.noca_credentials", "CredentialError"),
    "CredentialMetadata": ("omniverse.security.noca_credentials", "CredentialMetadata"),
    "CredentialStore": ("omniverse.security.noca_credentials", "CredentialStore"),
    "CredentialStoreConfig": ("omniverse.security.noca_credentials", "CredentialStoreConfig"),
    "InMemoryVaultBackend": ("omniverse.security.noca_credentials", "InMemoryVaultBackend"),
    "is_valid_reference": ("omniverse.security.noca_credentials", "is_valid_reference"),
    "GuardrailDecision": ("omniverse.security.noca_guardrails", "GuardrailDecision"),
    "GuardrailsConfig": ("omniverse.security.noca_guardrails", "GuardrailsConfig"),
    "extract_user_text": ("omniverse.security.noca_guardrails", "extract_user_text"),
    "preflight_input_guardrail": ("omniverse.security.noca_guardrails", "preflight_input_guardrail"),
    "validate_guardrails_endpoint": ("omniverse.security.noca_guardrails", "validate_guardrails_endpoint"),
    "ECC_MEMORY_INCOMPLETE": ("omniverse.security.ecc_vault", "ECC_MEMORY_INCOMPLETE"),
    "MEMORY_SCHEMA_VERSION": ("omniverse.security.ecc_vault", "MEMORY_SCHEMA_VERSION"),
    "MemoryDocument": ("omniverse.security.ecc_vault", "MemoryDocument"),
    "MemoryIncompleteError": ("omniverse.security.ecc_vault", "MemoryIncompleteError"),
    "MemorySearchResult": ("omniverse.security.ecc_vault", "MemorySearchResult"),
    "MemorySecretError": ("omniverse.security.ecc_vault", "MemorySecretError"),
    "MemoryVault": ("omniverse.security.ecc_vault", "MemoryVault"),
    "MemoryVaultError": ("omniverse.security.ecc_vault", "MemoryVaultError"),
    "AuditCheck": ("omniverse.security.harness_audit", "AuditCheck"),
    "HarnessAuditReport": ("omniverse.security.harness_audit", "HarnessAuditReport"),
    "IocFinding": ("omniverse.security.harness_audit", "IocFinding"),
    "IocScanResult": ("omniverse.security.harness_audit", "IocScanResult"),
    "audit_repository": ("omniverse.security.harness_audit", "audit_repository"),
    "load_ioc_database": ("omniverse.security.harness_audit", "load_ioc_database"),
    "scan_supply_chain_iocs": ("omniverse.security.harness_audit", "scan_supply_chain_iocs"),
}

__all__ = [
    "ECC_MEMORY_INCOMPLETE",
    "MEMORY_SCHEMA_VERSION",
    "AuditCheck",
    "CredentialBackend",
    "CredentialError",
    "CredentialMetadata",
    "CredentialStore",
    "CredentialStoreConfig",
    "DpapiVaultBackend",
    "GuardrailDecision",
    "GuardrailsConfig",
    "HarnessAuditReport",
    "InMemoryVaultBackend",
    "IocFinding",
    "IocScanResult",
    "MemoryDocument",
    "MemoryIncompleteError",
    "MemorySearchResult",
    "MemorySecretError",
    "MemoryVault",
    "MemoryVaultError",
    "audit_repository",
    "extract_user_text",
    "is_valid_reference",
    "load_ioc_database",
    "preflight_input_guardrail",
    "scan_supply_chain_iocs",
    "validate_guardrails_endpoint",
]


def __getattr__(name: str) -> Any:
    if name in _EXPORTS:
        module_name, attr_name = _EXPORTS[name]
        value = getattr(import_module(module_name), attr_name)
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
