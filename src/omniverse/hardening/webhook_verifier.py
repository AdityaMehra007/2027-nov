"""HTTPS-only webhook URL validation, HMAC-SHA256 signing, and replay-nonce defense (L03-20, L03-21)."""

from __future__ import annotations

import hashlib
import hmac
import ipaddress
import time
from urllib.parse import urlparse

DEFAULT_MAX_SKEW_SECONDS = 300.0


class WebhookSecurityError(ValueError):
    """Raised when a webhook URL or signed request fails verification."""


class ReplayNonceStore:
    """In-memory bounded nonce cache preventing webhook replays inside the skew window."""

    def __init__(self, ttl_seconds: float = DEFAULT_MAX_SKEW_SECONDS) -> None:
        self.ttl_seconds = ttl_seconds
        self._seen: dict[str, float] = {}

    def _prune(self, now: float) -> None:
        cutoff = now - self.ttl_seconds
        expired = [nonce for nonce, ts in self._seen.items() if ts < cutoff]
        for nonce in expired:
            del self._seen[nonce]

    def check_and_record(self, nonce: str, now: float) -> None:
        """Raise `WebhookSecurityError` if `nonce` was already seen inside the TTL window."""
        if not nonce or not nonce.strip():
            raise WebhookSecurityError("Missing webhook nonce")
        self._prune(now)
        if nonce in self._seen:
            raise WebhookSecurityError(f"Webhook replay detected for nonce '{nonce}'")
        self._seen[nonce] = now


def validate_webhook_url(url: str, *, allow_loopback_http: bool = False) -> str:
    """Require HTTPS for external webhooks; optionally allow loopback HTTP for local testing."""
    parsed = urlparse(url.strip())
    if not parsed.netloc:
        raise WebhookSecurityError("Webhook URL must include a host")
    scheme = parsed.scheme.lower()
    if scheme == "https":
        return url.strip()
    if scheme == "http" and allow_loopback_http:
        host = (parsed.hostname or "").lower()
        if host == "localhost":
            return url.strip()
        try:
            if ipaddress.ip_address(host).is_loopback:
                return url.strip()
        except ValueError:
            pass
    raise WebhookSecurityError("External webhooks must use HTTPS")


def sign_webhook_payload(secret: str, timestamp: str, nonce: str, body: bytes) -> str:
    """Compute canonical `sha256=<hex>` HMAC-SHA256 over `timestamp.nonce.body`."""
    if not secret:
        raise WebhookSecurityError("Webhook signing secret must be non-empty")
    mac = hmac.new(secret.encode("utf-8"), digestmod=hashlib.sha256)
    mac.update(timestamp.encode("utf-8"))
    mac.update(b".")
    mac.update(nonce.encode("utf-8"))
    mac.update(b".")
    mac.update(body)
    return f"sha256={mac.hexdigest()}"


def verify_webhook_request(
    *,
    secret: str,
    timestamp: str,
    nonce: str,
    signature: str,
    body: bytes,
    nonce_store: ReplayNonceStore,
    max_skew_seconds: float = DEFAULT_MAX_SKEW_SECONDS,
    now: float | None = None,
) -> bool:
    """Verify timestamp window, constant-time HMAC-SHA256 signature, and nonce uniqueness."""
    current = time.time() if now is None else now
    try:
        ts_val = float(timestamp)
    except ValueError as exc:
        raise WebhookSecurityError("Invalid webhook timestamp") from exc

    if abs(current - ts_val) > max_skew_seconds:
        raise WebhookSecurityError(
            f"Webhook timestamp outside replay window ({int(max_skew_seconds)}s)"
        )

    expected = sign_webhook_payload(secret, timestamp, nonce, body)
    if not hmac.compare_digest(expected, signature.strip()):
        raise WebhookSecurityError("Invalid webhook HMAC signature")

    nonce_store.check_and_record(nonce, current)
    return True
