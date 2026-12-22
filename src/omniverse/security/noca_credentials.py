"""Reference-only opaque credential handles modeled on NVIDIA/NOCA.

Configs, journals, and error messages hold versioned references of the form:
    ocu1:<namespace>:<family>:<resource_hash>:<generation>

- `namespace`: 32 lowercase hex characters identifying the store instance.
- `family`: logical secret family matching `[a-z][a-z0-9_-]{0,31}`.
- `resource_hash`: 64 lowercase hex characters (SHA-256 of the logical resource name).
- `generation`: 32 lowercase hex characters enabling safe secret rotation.

No secret material or plaintext resource name ever appears in a reference,
metadata record, list response, or error message.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import secrets
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Protocol

REFERENCE_PATTERN = re.compile(
    r"^ocu1:[a-f0-9]{32}:[a-z][a-z0-9_-]{0,31}:[a-f0-9]{64}:[a-f0-9]{32}$"
)
FAMILY_PATTERN = re.compile(r"^[a-z][a-z0-9_-]{0,31}$")
SUPPORTED_BACKENDS = frozenset({"memory", "os-keyring", "systemd-creds", "dpapi"})
MAX_SECRET_BYTES = 1024 * 1024


class CredentialError(RuntimeError):
    """Typed credential error that intentionally omits secret payloads."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


class CredentialBackend(Protocol):
    """Pluggable vault backend interface (mirrors NOCA's credentials.Backend)."""

    def create(self, reference: str, secret: bytes) -> None: ...

    def read(self, reference: str) -> bytes: ...

    def delete(self, reference: str) -> None: ...

    def probe(self) -> None: ...


class InMemoryVaultBackend:
    """In-memory backend for unit tests and ephemeral simulations."""

    def __init__(self, *, locked: bool = False, unavailable: bool = False) -> None:
        self._items: dict[str, bytes] = {}
        self.locked = locked
        self.unavailable = unavailable

    def _check_ready(self) -> None:
        if self.unavailable:
            raise CredentialError("credential_backend_unavailable")
        if self.locked:
            raise CredentialError("credential_locked")

    def probe(self) -> None:
        self._check_ready()

    def create(self, reference: str, secret: bytes) -> None:
        self._check_ready()
        if reference in self._items:
            raise CredentialError("credential_conflict")
        self._items[reference] = bytes(secret)

    def read(self, reference: str) -> bytes:
        self._check_ready()
        if reference not in self._items:
            raise CredentialError("credential_missing")
        return bytes(self._items[reference])

    def delete(self, reference: str) -> None:
        self._check_ready()
        self._items.pop(reference, None)


@dataclass(frozen=True)
class CredentialStoreConfig:
    version: int
    backend: str
    namespace: str


@dataclass(frozen=True)
class CredentialMetadata:
    reference: str
    family: str
    resource_hash: str
    generation: str
    created_at: str
    status: str = "active"


def is_valid_reference(ref: str) -> bool:
    """Return True if `ref` conforms strictly to the opaque `ocu1:` schema."""
    return bool(REFERENCE_PATTERN.match(ref))


def _hash_resource(resource_name: str) -> str:
    return hashlib.sha256(resource_name.encode("utf-8")).hexdigest()


def _random_id() -> str:
    return secrets.token_hex(16)


def _write_private_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    encoded = (json.dumps(payload, indent=2) + "\n").encode("utf-8")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        os.write(fd, encoded)
    finally:
        os.close(fd)
    tmp.replace(path)


class CredentialStore:
    """Manages versioned opaque secret references without exposing raw secrets."""

    def __init__(self, root: Path | str, backend: CredentialBackend) -> None:
        self.root = Path(root)
        self.backend = backend
        self._config_path = self.root / "credential-store.json"
        self._journal_path = self.root / "credential-journal.json"

    def configure(self, backend_name: str) -> CredentialStoreConfig:
        if backend_name not in SUPPORTED_BACKENDS:
            raise CredentialError("credential_backend_unsupported")
        if self._config_path.exists():
            existing = self.configuration()
            if existing.backend != backend_name:
                raise CredentialError("credential_conflict")
            return existing
        cfg = CredentialStoreConfig(
            version=1,
            backend=backend_name,
            namespace=_random_id(),
        )
        _write_private_json(
            self._config_path,
            {"version": cfg.version, "backend": cfg.backend, "namespace": cfg.namespace},
        )
        return cfg

    def configuration(self) -> CredentialStoreConfig:
        if not self._config_path.exists():
            raise CredentialError("credential_missing")
        try:
            raw = json.loads(self._config_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise CredentialError("credential_corrupt") from exc
        version = raw.get("version")
        backend_name = raw.get("backend")
        namespace = raw.get("namespace")
        if version != 1 or not isinstance(namespace, str) or len(namespace) != 32:
            raise CredentialError("credential_corrupt")
        if backend_name not in SUPPORTED_BACKENDS:
            raise CredentialError("credential_backend_unsupported")
        return CredentialStoreConfig(version=1, backend=backend_name, namespace=namespace)

    def _load_journal(self) -> list[dict]:
        if not self._journal_path.exists():
            return []
        try:
            data = json.loads(self._journal_path.read_text(encoding="utf-8"))
            if not isinstance(data, list):
                raise CredentialError("credential_corrupt")
            return data
        except (OSError, json.JSONDecodeError) as exc:
            raise CredentialError("credential_corrupt") from exc

    def _save_journal(self, entries: list[dict]) -> None:
        self._write_list(entries)

    def _write_list(self, entries: list[dict]) -> None:
        self.root.mkdir(parents=True, exist_ok=True)
        tmp = self._journal_path.with_suffix(".json.tmp")
        encoded = (json.dumps(entries, indent=2) + "\n").encode("utf-8")
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        try:
            os.write(fd, encoded)
        finally:
            os.close(fd)
        tmp.replace(self._journal_path)

    def store(self, family: str, resource_name: str, secret: bytes | str) -> str:
        """Persist a secret in the backend and return only its opaque reference."""
        cfg = self.configuration()
        if not FAMILY_PATTERN.match(family):
            raise CredentialError("credential_corrupt")
        if not resource_name.strip():
            raise CredentialError("credential_corrupt")
        secret_bytes = secret.encode("utf-8") if isinstance(secret, str) else bytes(secret)
        if len(secret_bytes) > MAX_SECRET_BYTES:
            raise CredentialError("credential_corrupt")

        resource_hash = _hash_resource(resource_name)
        generation = _random_id()
        reference = f"ocu1:{cfg.namespace}:{family}:{resource_hash}:{generation}"

        self.backend.create(reference, secret_bytes)

        entries = self._load_journal()
        entries.append(
            {
                "reference": reference,
                "family": family,
                "resource_hash": resource_hash,
                "generation": generation,
                "created_at": datetime.now(UTC).isoformat(),
                "status": "active",
            }
        )
        self._save_journal(entries)
        return reference

    def resolve(self, reference: str) -> bytes:
        """Resolve an opaque reference from the backend. Never logs the value."""
        if not is_valid_reference(reference):
            raise CredentialError("credential_corrupt")
        return self.backend.read(reference)

    def rotate(self, old_reference: str, resource_name: str, new_secret: bytes | str) -> str:
        """Create a new generation while retaining the old reference until retired."""
        if not is_valid_reference(old_reference):
            raise CredentialError("credential_corrupt")
        _, _, family, old_hash, _ = old_reference.split(":")
        if _hash_resource(resource_name) != old_hash:
            raise CredentialError("credential_conflict")
        return self.store(family, resource_name, new_secret)

    def retire(self, reference: str) -> None:
        """Delete a secret generation from the backend and mark it retired in journal."""
        if not is_valid_reference(reference):
            raise CredentialError("credential_corrupt")
        self.backend.delete(reference)
        entries = self._load_journal()
        for entry in entries:
            if entry.get("reference") == reference:
                entry["status"] = "retired"
        self._save_journal(entries)

    def list_references(self, family: str | None = None) -> list[CredentialMetadata]:
        """Return opaque metadata records only (zero secret material)."""
        entries = self._load_journal()
        result: list[CredentialMetadata] = []
        for entry in entries:
            if family and entry.get("family") != family:
                continue
            result.append(
                CredentialMetadata(
                    reference=entry["reference"],
                    family=entry["family"],
                    resource_hash=entry["resource_hash"],
                    generation=entry["generation"],
                    created_at=entry["created_at"],
                    status=entry.get("status", "active"),
                )
            )
        return result

    def doctor(self) -> dict[str, str]:
        """Verify store configuration and backend round-trip readiness."""
        cfg = self.configuration()
        self.backend.probe()
        probe_ref = f"ocu1:{cfg.namespace}:doctor:{_hash_resource('probe')}:{_random_id()}"
        self.backend.create(probe_ref, b"probe")
        try:
            roundtrip = self.backend.read(probe_ref)
            if roundtrip != b"probe":
                raise CredentialError("credential_corrupt")
        finally:
            self.backend.delete(probe_ref)
        return {"status": "ok", "backend": cfg.backend, "namespace": cfg.namespace}
