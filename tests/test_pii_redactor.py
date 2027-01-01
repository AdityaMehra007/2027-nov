"""Tests for PII and secret redaction filter (L03-29)."""

from __future__ import annotations

from omniverse.hardening.pii_redactor import is_luhn_valid, redact_payload, redact_text


def test_luhn_check_distinguishes_valid_and_invalid_cards() -> None:
    assert is_luhn_valid("4111111111111111") is True
    assert is_luhn_valid("4111111111111112") is False
    assert is_luhn_valid("1234567890123456") is False


def test_redact_text_scrubs_secrets_emails_phones_pan_and_valid_cards() -> None:
    raw = (
        "Contact jane.doe@example.com or +91-9876543210; "
        "PAN ABCDE1234F; card 4111-1111-1111-1111; "
        "key sk-abcdefghijklmnopqrstuvwxyz123456; "
        "gh ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789; "
        "aws AKIAIOSFODNN7EXAMPLE; "
        "Authorization: Bearer eyJhbGciOiJIUzI1NiJ9.abcdef.ghijkl"
    )
    res = redact_text(raw)
    assert res.redaction_count >= 7
    for leaked in (
        "jane.doe@example.com",
        "9876543210",
        "ABCDE1234F",
        "4111-1111-1111-1111",
        "sk-abcdefghijklmnopqrstuvwxyz123456",
        "ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
        "AKIAIOSFODNN7EXAMPLE",
        "eyJhbGciOiJIUzI1NiJ9",
    ):
        assert leaked not in res.text


def test_redact_text_preserves_non_luhn_numeric_ids() -> None:
    raw = "request_id=1234567890123456 status=200"
    res = redact_text(raw)
    assert "1234567890123456" in res.text
    assert res.redaction_count == 0


def test_redact_payload_recurses_nested_structures() -> None:
    payload = {
        "user": {"email": "ops@company.org"},
        "items": ["ok", "token=ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"],
        "count": 3,
    }
    cleaned = redact_payload(payload)
    assert "ops@company.org" not in cleaned["user"]["email"]
    assert "ghp_" not in cleaned["items"][1]
    assert cleaned["count"] == 3
