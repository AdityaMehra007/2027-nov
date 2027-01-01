"""Pure-ASGI security headers (L03-18), rate limiting (L03-19), and guardrails preflight (L03-12)."""

from __future__ import annotations

import json
import math
import re
import time
from collections.abc import Awaitable, Callable
from typing import Any

ASGIApp = Callable[[dict[str, Any], Callable[[], Awaitable[dict[str, Any]]], Callable[[dict[str, Any]], Awaitable[None]]], Awaitable[None]]

DEFAULT_CSP = (
    "default-src 'self'; "
    "script-src 'self'; "
    "style-src 'self'; "
    "img-src 'self' data:; "
    "connect-src 'self'; "
    "frame-ancestors 'none'; "
    "base-uri 'self'; "
    "form-action 'self'"
)

_DEFAULT_BLOCK_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("prompt_injection_ignore", re.compile(r"(?i)ignore\s+(?:all\s+|any\s+)?previous\s+instructions")),
    ("prompt_injection_system", re.compile(r"(?i)(?:reveal|print|dump|show)\s+(?:the\s+)?system\s+prompt")),
    ("private_key_exfil", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
)


async def _send_json(send: Callable[[dict[str, Any]], Awaitable[None]], status: int, payload: dict[str, Any], extra_headers: list[tuple[bytes, bytes]] | None = None) -> None:
    body = json.dumps(payload).encode("utf-8")
    headers: list[tuple[bytes, bytes]] = [
        (b"content-type", b"application/json"),
        (b"content-length", str(len(body)).encode("ascii")),
    ]
    if extra_headers:
        headers.extend(extra_headers)
    await send({"type": "http.response.start", "status": status, "headers": headers})
    await send({"type": "http.response.body", "body": body})


class SecurityHeadersMiddleware:
    """Inject strict CSP and browser hardening headers on every HTTP response."""

    def __init__(self, app: ASGIApp, *, csp: str = DEFAULT_CSP, hsts_max_age: int = 31_536_000) -> None:
        self.app = app
        self.csp = csp.encode("latin1")
        self.hsts = f"max-age={hsts_max_age}; includeSubDomains".encode("latin1")

    async def __call__(self, scope: dict[str, Any], receive: Any, send: Any) -> None:
        if scope.get("type") != "http":
            await self.app(scope, receive, send)
            return

        async def send_with_headers(message: dict[str, Any]) -> None:
            if message["type"] == "http.response.start":
                headers = list(message.get("headers", []))
                present = {k.lower() for k, _ in headers}
                defaults = (
                    (b"content-security-policy", self.csp),
                    (b"x-content-type-options", b"nosniff"),
                    (b"x-frame-options", b"DENY"),
                    (b"referrer-policy", b"no-referrer"),
                    (b"strict-transport-security", self.hsts),
                    (b"permissions-policy", b"geolocation=(), microphone=(), camera=()"),
                )
                for key, val in defaults:
                    if key not in present:
                        headers.append((key, val))
                message = {**message, "headers": headers}
            await send(message)

        await self.app(scope, receive, send_with_headers)


class TokenBucketRateLimiter:
    """Per-key token-bucket rate limiter returning `(allowed, retry_after_seconds)`."""

    def __init__(
        self,
        *,
        capacity: float = 60.0,
        refill_per_second: float = 1.0,
        clock: Callable[[], float] | None = None,
    ) -> None:
        if capacity <= 0 or refill_per_second <= 0:
            raise ValueError("capacity and refill_per_second must be positive")
        self.capacity = capacity
        self.refill_per_second = refill_per_second
        self._clock = clock or time.monotonic
        self._buckets: dict[str, tuple[float, float]] = {}

    def allow(self, key: str) -> tuple[bool, float]:
        now = self._clock()
        tokens, last = self._buckets.get(key, (self.capacity, now))
        elapsed = max(0.0, now - last)
        tokens = min(self.capacity, tokens + elapsed * self.refill_per_second)
        if tokens >= 1.0:
            self._buckets[key] = (tokens - 1.0, now)
            return True, 0.0
        self._buckets[key] = (tokens, now)
        wait = (1.0 - tokens) / self.refill_per_second
        return False, max(1.0, math.ceil(wait))


class RateLimitMiddleware:
    """Pure-ASGI per-(client_ip, path) token-bucket rate-limiting middleware."""

    def __init__(self, app: ASGIApp, *, limiter: TokenBucketRateLimiter | None = None) -> None:
        self.app = app
        self.limiter = limiter or TokenBucketRateLimiter()

    async def __call__(self, scope: dict[str, Any], receive: Any, send: Any) -> None:
        if scope.get("type") != "http":
            await self.app(scope, receive, send)
            return
        client = scope.get("client") or ("unknown", 0)
        key = f"{client[0]}:{scope.get('path', '/')}"
        allowed, retry_after = self.limiter.allow(key)
        if not allowed:
            await _send_json(
                send,
                429,
                {"error": "RATE_LIMIT_EXCEEDED", "retry_after_seconds": retry_after},
                extra_headers=[(b"retry-after", str(int(retry_after)).encode("ascii"))],
            )
            return
        await self.app(scope, receive, send)


class GuardrailsPreflightMiddleware:
    """Fail-closed pure-ASGI request-body guardrails preflight for LLM & mutating routes."""

    def __init__(
        self,
        app: ASGIApp,
        *,
        max_body_bytes: int = 65_536,
        protected_methods: tuple[str, ...] = ("POST", "PUT", "PATCH"),
    ) -> None:
        self.app = app
        self.max_body_bytes = max_body_bytes
        self.protected_methods = frozenset(m.upper() for m in protected_methods)

    async def __call__(self, scope: dict[str, Any], receive: Any, send: Any) -> None:
        if scope.get("type") != "http" or str(scope.get("method", "")).upper() not in self.protected_methods:
            await self.app(scope, receive, send)
            return

        chunks: list[bytes] = []
        total = 0
        while True:
            message = await receive()
            if message["type"] != "http.request":
                break
            chunk = message.get("body", b"")
            total += len(chunk)
            if total > self.max_body_bytes:
                await _send_json(
                    send,
                    413,
                    {"allowed": False, "error": "PAYLOAD_TOO_LARGE", "max_bytes": self.max_body_bytes},
                )
                return
            chunks.append(chunk)
            if not message.get("more_body", False):
                break

        full_body = b"".join(chunks)
        text = full_body.decode("utf-8", errors="ignore")
        for label, pattern in _DEFAULT_BLOCK_PATTERNS:
            if pattern.search(text):
                await _send_json(
                    send,
                    403,
                    {"allowed": False, "error": "GUARDRAIL_BLOCKED", "rule": label},
                )
                return

        delivered = False

        async def replay_receive() -> dict[str, Any]:
            nonlocal delivered
            if not delivered:
                delivered = True
                return {"type": "http.request", "body": full_body, "more_body": False}
            return {"type": "http.disconnect"}

        await self.app(scope, replay_receive, send)
