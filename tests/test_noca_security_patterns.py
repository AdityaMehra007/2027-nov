"""Tests for NOCA-inspired reference-only credentials and fail-closed guardrails."""

from __future__ import annotations

import json
from pathlib import Path

import httpx
import pytest

from omniverse.security import (
    CredentialError,
    CredentialStore,
    GuardrailsConfig,
    InMemoryVaultBackend,
    is_valid_reference,
    preflight_input_guardrail,
    validate_guardrails_endpoint,
)


def test_credential_store_reference_only_and_rotation(tmp_path: Path) -> None:
    backend = InMemoryVaultBackend()
    store = CredentialStore(tmp_path / "vault", backend=backend)

    cfg = store.configure("memory")
    assert cfg.backend == "memory"
    assert store.doctor()["status"] == "ok"

    secret_value = "sk-super-secret-token-12345"
    ref1 = store.store("router_api_key", "nvidia-nim-prod", secret_value)
    assert is_valid_reference(ref1)
    assert secret_value not in ref1
    assert "nvidia-nim-prod" not in ref1

    # Metadata journal must contain zero secret values or plaintext names.
    journal_text = (tmp_path / "vault" / "credential-journal.json").read_text(encoding="utf-8")
    assert secret_value not in journal_text
    assert "nvidia-nim-prod" not in journal_text

    assert store.resolve(ref1).decode("utf-8") == secret_value

    # Rotation creates a new generation while old stays valid until retired.
    ref2 = store.rotate(ref1, "nvidia-nim-prod", "sk-rotated-token-67890")
    assert is_valid_reference(ref2)
    assert ref2 != ref1
    assert store.resolve(ref1).decode("utf-8") == secret_value
    assert store.resolve(ref2).decode("utf-8") == "sk-rotated-token-67890"

    store.retire(ref1)
    with pytest.raises(CredentialError, match="credential_missing"):
        store.resolve(ref1)

    metas = store.list_references(family="router_api_key")
    assert len(metas) == 2
    assert {m.status for m in metas} == {"active", "retired"}


def test_credential_store_fails_closed_when_locked_or_wrong_backend(tmp_path: Path) -> None:
    backend = InMemoryVaultBackend(locked=True)
    store = CredentialStore(tmp_path / "vault", backend=backend)
    store.configure("memory")

    with pytest.raises(CredentialError, match="credential_conflict"):
        store.configure("systemd-creds")

    with pytest.raises(CredentialError, match="credential_locked"):
        store.store("api", "svc", "secret")

    with pytest.raises(CredentialError, match="credential_corrupt"):
        store.resolve("not-a-valid-ref")


def _mock_transport(status_code: int, body: dict | str) -> httpx.MockTransport:
    def handler(request: httpx.Request) -> httpx.Response:
        if isinstance(body, str):
            return httpx.Response(status_code, text=body)
        return httpx.Response(status_code, json=body)

    return httpx.MockTransport(handler)


def test_guardrails_passed_and_blocked() -> None:
    cfg = GuardrailsConfig(enabled=True, url="http://127.0.0.1:8000")
    payload = {"messages": [{"role": "user", "content": "hello world"}]}

    ok = preflight_input_guardrail(
        "/v1/chat/completions",
        payload,
        cfg,
        transport=_mock_transport(200, {"status": "passed", "content": "hello world"}),
    )
    assert ok.allowed is True
    assert ok.status_code == 200
    assert ok.verdict == "passed"

    blocked = preflight_input_guardrail(
        "/v1/chat/completions",
        payload,
        cfg,
        transport=_mock_transport(200, {"status": "blocked", "content": ""}),
    )
    assert blocked.allowed is False
    assert blocked.status_code == 403
    assert blocked.error_code == "guardrail_blocked"


def test_guardrails_fail_closed_on_modified_mismatch_error_and_redirect() -> None:
    cfg = GuardrailsConfig(enabled=True, url="http://127.0.0.1:8000")
    payload = {"messages": [{"role": "user", "content": "check me"}]}

    # Modified verdict -> 503
    mod = preflight_input_guardrail(
        "/v1/chat/completions",
        payload,
        cfg,
        transport=_mock_transport(200, {"status": "modified", "content": "rewritten"}),
    )
    assert mod.allowed is False
    assert mod.status_code == 503

    # Passed verdict with mutated content -> 503
    mismatch = preflight_input_guardrail(
        "/v1/chat/completions",
        payload,
        cfg,
        transport=_mock_transport(200, {"status": "passed", "content": "tampered"}),
    )
    assert mismatch.allowed is False
    assert mismatch.status_code == 503
    assert mismatch.verdict == "mismatch"

    # Redirect must NOT be followed -> 503
    redir = preflight_input_guardrail(
        "/v1/chat/completions",
        payload,
        cfg,
        transport=_mock_transport(302, {"status": "passed", "content": "check me"}),
    )
    assert redir.allowed is False
    assert redir.status_code == 503

    # Malformed JSON -> 503
    bad_json = preflight_input_guardrail(
        "/v1/chat/completions",
        payload,
        cfg,
        transport=_mock_transport(200, "{not-json"),
    )
    assert bad_json.allowed is False
    assert bad_json.status_code == 503


def test_guardrails_non_text_skipped_and_loop_prevention() -> None:
    cfg = GuardrailsConfig(enabled=True, url="http://127.0.0.1:8000")

    # Non-text image content -> 400
    non_text = preflight_input_guardrail(
        "/v1/chat/completions",
        {"messages": [{"role": "user", "content": [{"type": "image_url", "url": "x"}]}]},
        cfg,
    )
    assert non_text.allowed is False
    assert non_text.status_code == 400
    assert non_text.error_code == "guardrail_input_unsupported"

    # Tool continuation with no user message -> skipped (allowed)
    skipped = preflight_input_guardrail(
        "/v1/chat/completions",
        {"messages": [{"role": "tool", "content": json.dumps({"ok": True})}]},
        cfg,
    )
    assert skipped.allowed is True
    assert skipped.verdict == "skipped"

    # Responses API works too
    resp_ok = preflight_input_guardrail(
        "/v1/responses",
        {"input": "summarize status"},
        cfg,
        transport=_mock_transport(200, {"status": "passed", "content": "summarize status"}),
    )
    assert resp_ok.allowed is True

    # Loop prevention rejects pointing guardrails at the router endpoint
    with pytest.raises(ValueError, match="cannot point to the model router"):
        validate_guardrails_endpoint(
            "http://127.0.0.1:8090", "http://host.openshell.internal:8090/v1"
        )
    # Direct external endpoint succeeds
    validate_guardrails_endpoint(
        "https://integrate.api.nvidia.com/v1", "http://host.openshell.internal:8090/v1"
    )
