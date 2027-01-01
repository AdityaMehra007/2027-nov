"""Tests for HTTPS-only webhook URL validation, HMAC-SHA256 signing, and replay nonce defense (L03-20, L03-21)."""

from __future__ import annotations

import pytest

from omniverse.hardening.webhook_verifier import (
    ReplayNonceStore,
    WebhookSecurityError,
    sign_webhook_payload,
    validate_webhook_url,
    verify_webhook_request,
)


def test_validate_webhook_url_enforces_https() -> None:
    assert validate_webhook_url("https://hooks.example.com/events") == "https://hooks.example.com/events"

    with pytest.raises(WebhookSecurityError, match="HTTPS"):
        validate_webhook_url("http://hooks.example.com/events")

    with pytest.raises(WebhookSecurityError):
        validate_webhook_url("ftp://hooks.example.com/events")

    assert (
        validate_webhook_url("http://127.0.0.1:8080/hook", allow_loopback_http=True)
        == "http://127.0.0.1:8080/hook"
    )
    with pytest.raises(WebhookSecurityError, match="HTTPS"):
        validate_webhook_url("http://10.0.0.1:8080/hook", allow_loopback_http=True)


def test_verify_webhook_request_checks_hmac_skew_and_replay_nonce() -> None:
    secret = "whsec_test_signing_secret"
    body = b'{"event":"invoice.paid","amount":1000}'
    now = 1_767_225_600.0
    ts = str(int(now))
    nonce = "nonce-abc-123"
    sig = sign_webhook_payload(secret, ts, nonce, body)
    store = ReplayNonceStore()

    assert verify_webhook_request(
        secret=secret,
        timestamp=ts,
        nonce=nonce,
        signature=sig,
        body=body,
        nonce_store=store,
        now=now,
    ) is True

    # Replay with same nonce must fail.
    with pytest.raises(WebhookSecurityError, match="replay"):
        verify_webhook_request(
            secret=secret,
            timestamp=ts,
            nonce=nonce,
            signature=sig,
            body=body,
            nonce_store=store,
            now=now + 10,
        )

    # Stale timestamp (> 300s) must fail.
    old_ts = str(int(now - 301))
    old_sig = sign_webhook_payload(secret, old_ts, "nonce-old", body)
    with pytest.raises(WebhookSecurityError, match="window"):
        verify_webhook_request(
            secret=secret,
            timestamp=old_ts,
            nonce="nonce-old",
            signature=old_sig,
            body=body,
            nonce_store=store,
            now=now,
        )

    # Future timestamp (> 300s skew) must fail.
    fut_ts = str(int(now + 301))
    fut_sig = sign_webhook_payload(secret, fut_ts, "nonce-fut", body)
    with pytest.raises(WebhookSecurityError, match="window"):
        verify_webhook_request(
            secret=secret,
            timestamp=fut_ts,
            nonce="nonce-fut",
            signature=fut_sig,
            body=body,
            nonce_store=store,
            now=now,
        )

    # Tampered signature must fail.
    with pytest.raises(WebhookSecurityError, match="signature"):
        verify_webhook_request(
            secret=secret,
            timestamp=ts,
            nonce="nonce-bad-sig",
            signature="sha256=" + "0" * 64,
            body=body,
            nonce_store=store,
            now=now,
        )
