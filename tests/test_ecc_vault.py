"""Tests for the ECC v1-compatible create-only Markdown memory vault."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from omniverse.security.ecc_vault import (
    ECC_MEMORY_INCOMPLETE,
    MEMORY_SCHEMA_VERSION,
    MemoryIncompleteError,
    MemorySecretError,
    MemoryVault,
    MemoryVaultError,
)


def test_save_and_read_create_only_with_unreviewed_trust(tmp_path: Path) -> None:
    vault = MemoryVault(tmp_path / ".ecc" / "memory", harness="antigravity")

    doc = vault.save(
        memory_id="decision-auth-mode",
        title="Use opaque credential handles",
        body="Store references only; resolve raw tokens inside the backend.",
        tags=["security", "noca"],
    )

    assert doc.schema == MEMORY_SCHEMA_VERSION
    assert doc.trust == "unreviewed"
    assert doc.harness == "antigravity"
    assert doc.path.exists()
    assert doc.path.suffix == ".md"

    loaded = vault.read("decision-auth-mode")
    assert loaded.memory_id == "decision-auth-mode"
    assert loaded.title == "Use opaque credential handles"
    assert loaded.trust == "unreviewed"
    assert loaded.tags == ("security", "noca")
    assert "opaque" in loaded.body.lower() or "references only" in loaded.body.lower()


def test_save_is_strictly_create_only_and_supports_supersession(tmp_path: Path) -> None:
    vault = MemoryVault(tmp_path / "memory", harness="antigravity")
    vault.save("note-1", "First note", "Initial finding.")

    with pytest.raises(MemoryVaultError, match="already exists"):
        vault.save("note-1", "Overwrite attempt", "Should fail.")

    v2 = vault.save(
        "note-2",
        "Updated note",
        "Refined finding.",
        supersedes="note-1",
    )
    assert v2.supersedes == "note-1"
    loaded_v2 = vault.read("note-2")
    assert loaded_v2.supersedes == "note-1"


def test_save_rejects_credential_and_private_key_shapes(tmp_path: Path) -> None:
    vault = MemoryVault(tmp_path / "memory", harness="antigravity")

    secrets = [
        "api_key = sk-abcdefghijklmnopqrstuvwxyz123456",
        "token: ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
        "pat: github_pat_11AAAAAA0123456789abcdef_0123456789",
        "aws: AKIAIOSFODNN7EXAMPLE",
        "-----BEGIN OPENSSH PRIVATE KEY-----\nAAAA...\n-----END OPENSSH PRIVATE KEY-----",
        "-----BEGIN RSA PRIVATE KEY-----\nMIIE...\n-----END RSA PRIVATE KEY-----",
    ]
    for idx, secret_body in enumerate(secrets):
        with pytest.raises(MemorySecretError):
            vault.save(f"bad-{idx}", "Should reject", secret_body)

    assert vault.search("sk-").results == ()
    assert list((tmp_path / "memory").glob("*.md")) == []


def test_save_rejects_path_traversal_and_invalid_ids(tmp_path: Path) -> None:
    vault = MemoryVault(tmp_path / "memory", harness="antigravity")
    for bad_id in ("../escape", "a/b", "a\\b", "", "BAD UPPER", "bad id"):
        with pytest.raises(MemoryVaultError):
            vault.save(bad_id, "Bad", "Body")


def test_search_is_lexical_and_tracks_diagnostics(tmp_path: Path) -> None:
    vault = MemoryVault(tmp_path / "memory", harness="antigravity")
    vault.save("m-1", "SQLite WAL", "Use WAL mode for concurrent reads.", tags=["db"])
    vault.save("m-2", "FastAPI Routes", "Expose health endpoint.", tags=["api"])

    res = vault.search("concurrent WAL")
    assert res.incomplete is False
    assert len(res.results) == 1
    assert res.results[0].memory_id == "m-1"


def test_incomplete_scan_on_invalid_document_or_budget_exceeded(tmp_path: Path) -> None:
    vault_root = tmp_path / "memory"
    vault_root.mkdir(parents=True)
    vault = MemoryVault(vault_root, harness="antigravity", max_scan_bytes=120)

    vault.save("ok-1", "Small", "Short body.")
    vault.save("ok-2", "Second", "Another short body to exceed budget.")

    with pytest.raises(MemoryIncompleteError) as exc_info:
        vault.read("ok-1")
    assert exc_info.value.code == ECC_MEMORY_INCOMPLETE

    search_res = vault.search("Short")
    assert search_res.incomplete is True
    assert search_res.reason != ""

    # Corrupted frontmatter also triggers incomplete on direct read.
    clean_root = tmp_path / "corrupt-memory"
    clean_root.mkdir(parents=True)
    clean_vault = MemoryVault(clean_root, harness="antigravity")
    clean_vault.save("good-1", "Good", "Valid document.")
    (clean_root / "broken.md").write_text("not valid frontmatter", encoding="utf-8")

    with pytest.raises(MemoryIncompleteError) as exc_info2:
        clean_vault.read("good-1")
    assert exc_info2.value.code == ECC_MEMORY_INCOMPLETE


@pytest.mark.skipif(os.name == "nt", reason="POSIX symlink check")
def test_symlink_documents_are_rejected(tmp_path: Path) -> None:
    outside = tmp_path / "outside.md"
    outside.write_text("secret external file", encoding="utf-8")
    vault_root = tmp_path / "memory"
    vault_root.mkdir()
    os.symlink(outside, vault_root / "linked.md")

    vault = MemoryVault(vault_root, harness="antigravity")
    with pytest.raises(MemoryIncompleteError) as exc_info:
        vault.read("linked")
    assert exc_info.value.code == ECC_MEMORY_INCOMPLETE
