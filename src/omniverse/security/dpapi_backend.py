"""Windows DPAPI encrypted vault backend implementing CredentialBackend.

Uses Windows `CryptProtectData` / `CryptUnprotectData` (current-user scope) via ctypes
so secret bytes are encrypted at rest with OS-managed keys and never written in plaintext.
Fails closed with `credential_backend_unsupported` on non-Windows platforms.
"""

from __future__ import annotations

import ctypes
import hashlib
import os
import sys
from ctypes import wintypes
from pathlib import Path

from omniverse.security.noca_credentials import CredentialError


class _DATA_BLOB(ctypes.Structure):
    _fields_ = [
        ("cbData", wintypes.DWORD),
        ("pbData", ctypes.POINTER(ctypes.c_char)),
    ]


def _make_blob(data: bytes) -> tuple[_DATA_BLOB, ctypes.Array[ctypes.c_char]]:
    buf = ctypes.create_string_buffer(data, len(data))
    blob = _DATA_BLOB(len(data), ctypes.cast(buf, ctypes.POINTER(ctypes.c_char)))
    return blob, buf


def _dpapi_protect(plaintext: bytes) -> bytes:
    if sys.platform != "win32":
        raise CredentialError("credential_backend_unsupported")
    crypt32 = ctypes.windll.crypt32
    kernel32 = ctypes.windll.kernel32
    in_blob, _keep_buf = _make_blob(plaintext)
    out_blob = _DATA_BLOB()
    ok = crypt32.CryptProtectData(
        ctypes.byref(in_blob),
        "OMNIVERSE_OCU1",
        None,
        None,
        None,
        0,
        ctypes.byref(out_blob),
    )
    if not ok:
        raise CredentialError("credential_backend_unavailable")
    try:
        return ctypes.string_at(out_blob.pbData, out_blob.cbData)
    finally:
        kernel32.LocalFree(out_blob.pbData)


def _dpapi_unprotect(ciphertext: bytes) -> bytes:
    if sys.platform != "win32":
        raise CredentialError("credential_backend_unsupported")
    crypt32 = ctypes.windll.crypt32
    kernel32 = ctypes.windll.kernel32
    in_blob, _keep_buf = _make_blob(ciphertext)
    out_blob = _DATA_BLOB()
    ok = crypt32.CryptUnprotectData(
        ctypes.byref(in_blob),
        None,
        None,
        None,
        None,
        0,
        ctypes.byref(out_blob),
    )
    if not ok:
        raise CredentialError("credential_access_denied")
    try:
        return ctypes.string_at(out_blob.pbData, out_blob.cbData)
    finally:
        kernel32.LocalFree(out_blob.pbData)


class DpapiVaultBackend:
    """Stores DPAPI-encrypted secret blobs keyed by SHA-256 of the opaque reference."""

    def __init__(self, vault_dir: Path | str) -> None:
        self.vault_dir = Path(vault_dir)

    def _item_path(self, reference: str) -> Path:
        digest = hashlib.sha256(reference.encode("utf-8")).hexdigest()
        return self.vault_dir / f"{digest}.dpapi"

    def probe(self) -> None:
        if sys.platform != "win32":
            raise CredentialError("credential_backend_unsupported")
        sample = b"omniverse-dpapi-probe"
        encrypted = _dpapi_protect(sample)
        if _dpapi_unprotect(encrypted) != sample:
            raise CredentialError("credential_corrupt")

    def create(self, reference: str, secret: bytes) -> None:
        if sys.platform != "win32":
            raise CredentialError("credential_backend_unsupported")
        path = self._item_path(reference)
        if path.exists():
            raise CredentialError("credential_conflict")
        ciphertext = _dpapi_protect(secret)
        self.vault_dir.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".dpapi.tmp")
        flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_BINARY", 0)
        fd = os.open(tmp, flags, 0o600)
        try:
            os.write(fd, ciphertext)
        finally:
            os.close(fd)
        tmp.replace(path)

    def read(self, reference: str) -> bytes:
        if sys.platform != "win32":
            raise CredentialError("credential_backend_unsupported")
        path = self._item_path(reference)
        if not path.exists():
            raise CredentialError("credential_missing")
        try:
            ciphertext = path.read_bytes()
        except OSError as exc:
            raise CredentialError("credential_backend_unavailable") from exc
        return _dpapi_unprotect(ciphertext)

    def delete(self, reference: str) -> None:
        if sys.platform != "win32":
            raise CredentialError("credential_backend_unsupported")
        path = self._item_path(reference)
        if path.exists():
            path.unlink()
