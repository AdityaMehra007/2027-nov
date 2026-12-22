"""Fail-closed input guardrails preflight modeled on NVIDIA/NOCA router.

- Checks user text on `/v1/chat/completions` and `/v1/responses` before forwarding.
- `passed` (with exact unchanged content) -> allow (HTTP 200).
- `blocked` -> deny (HTTP 403, `guardrail_blocked`).
- `modified`, unknown status, content mismatch, HTTP error, redirect, or timeout
  -> fail closed (HTTP 503, `guardrail_unavailable`).
- Non-text user content when enabled -> reject (HTTP 400, `guardrail_input_unsupported`).
- Requests without a user message (e.g. tool continuations) -> skipped.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any
from urllib.parse import urlparse

import httpx

MAX_GUARDRAILS_RESPONSE_BYTES = 1 << 20


@dataclass(frozen=True)
class GuardrailsConfig:
    enabled: bool = False
    url: str = "http://127.0.0.1:8000"
    model: str = "nvidia/nemotron-3-ultra-550b-a55b"
    config_id: str = "noca-input"
    timeout_seconds: float = 10.0


@dataclass(frozen=True)
class GuardrailDecision:
    allowed: bool
    status_code: int
    verdict: str
    error_code: str | None = None
    message: str = ""


def validate_guardrails_endpoint(guardrails_url: str, router_url: str) -> None:
    """Prevent recursion where Guardrails calls back through the same router."""
    g = urlparse(guardrails_url.strip())
    r = urlparse(router_url.strip())
    if g.scheme not in {"http", "https"} or not g.hostname:
        raise ValueError("Guardrails URL must be a valid http:// or https:// endpoint")
    g_port = g.port or (443 if g.scheme == "https" else 80)
    r_port = r.port or (443 if r.scheme == "https" else 80)
    loopback = {"127.0.0.1", "localhost", "::1", "host.openshell.internal"}
    same_host = g.hostname.lower() == (r.hostname or "").lower() or (
        g.hostname.lower() in loopback and (r.hostname or "").lower() in loopback
    )
    if same_host and g_port == r_port:
        raise ValueError("Guardrails endpoint must be direct and cannot point to the model router")


def _extract_content_text(content: Any, *, expected_part_type: str) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for item in content:
            if not isinstance(item, dict):
                raise TypeError("content part must be an object")
            part_type = item.get("type")
            if part_type != expected_part_type:
                raise ValueError(f"unsupported non-text user content type: {part_type!r}")
            text = item.get("text")
            if not isinstance(text, str):
                raise TypeError("text content part must include string 'text'")
            parts.append(text)
        return "\n".join(parts)
    raise ValueError("user content must be a string or list of text parts")


def extract_user_text(path: str, payload: dict[str, Any]) -> tuple[str, bool]:
    """Extract concatenated user text from chat/completions or responses payloads."""
    if path == "/v1/responses":
        raw_input = payload.get("input")
        if raw_input is None:
            return "", False
        if isinstance(raw_input, str):
            return raw_input, True
        if isinstance(raw_input, list):
            inputs: list[str] = []
            for item in raw_input:
                if not isinstance(item, dict):
                    raise TypeError("responses input item must be an object")
                if item.get("role") != "user":
                    continue
                inputs.append(
                    _extract_content_text(item.get("content"), expected_part_type="input_text")
                )
            return "\n".join(inputs), bool(inputs)
        raise ValueError("responses input must be a string or array")

    messages = payload.get("messages")
    if not isinstance(messages, list):
        raise TypeError("chat messages must be an array")
    inputs = []
    for msg in messages:
        if not isinstance(msg, dict):
            raise TypeError("chat message must be an object")
        if msg.get("role") != "user":
            continue
        inputs.append(_extract_content_text(msg.get("content"), expected_part_type="text"))
    return "\n".join(inputs), bool(inputs)


def preflight_input_guardrail(
    path: str,
    payload: dict[str, Any],
    config: GuardrailsConfig,
    *,
    transport: httpx.BaseTransport | None = None,
) -> GuardrailDecision:
    """Run fail-closed input safety check before forwarding a request upstream."""
    if not config.enabled:
        return GuardrailDecision(allowed=True, status_code=200, verdict="disabled")

    try:
        user_text, found = extract_user_text(path, payload)
    except (TypeError, ValueError) as exc:
        return GuardrailDecision(
            allowed=False,
            status_code=400,
            verdict="unsupported",
            error_code="guardrail_input_unsupported",
            message=str(exc),
        )

    if not found or not user_text.strip():
        return GuardrailDecision(allowed=True, status_code=200, verdict="skipped")

    body = {
        "model": config.model,
        "messages": [{"role": "user", "content": user_text}],
        "guardrails": {"config_id": config.config_id, "rail_types": ["input"]},
    }
    endpoint = config.url.rstrip("/") + "/v1/checks"

    try:
        # Disable redirects so user text can only go to the configured safety service.
        with httpx.Client(
            timeout=config.timeout_seconds,
            follow_redirects=False,
            transport=transport,
        ) as client:
            response = client.post(endpoint, json=body)
    except httpx.HTTPError:
        return GuardrailDecision(
            allowed=False,
            status_code=503,
            verdict="unavailable",
            error_code="guardrail_unavailable",
            message="input guardrail check failed",
        )

    if response.status_code != 200:
        return GuardrailDecision(
            allowed=False,
            status_code=503,
            verdict="unavailable",
            error_code="guardrail_unavailable",
            message=f"guardrails returned HTTP {response.status_code}",
        )

    raw_bytes = response.content[:MAX_GUARDRAILS_RESPONSE_BYTES]
    try:
        result = json.loads(raw_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return GuardrailDecision(
            allowed=False,
            status_code=503,
            verdict="unavailable",
            error_code="guardrail_unavailable",
            message="invalid guardrails response JSON",
        )

    status = str(result.get("status", "")).strip().lower()
    content = result.get("content")
    if not status or not isinstance(content, str):
        return GuardrailDecision(
            allowed=False,
            status_code=503,
            verdict="unavailable",
            error_code="guardrail_unavailable",
            message="guardrails response is missing status or content",
        )

    if status == "passed":
        if content != user_text:
            return GuardrailDecision(
                allowed=False,
                status_code=503,
                verdict="mismatch",
                error_code="guardrail_unavailable",
                message="guardrails passed status changed input content",
            )
        return GuardrailDecision(allowed=True, status_code=200, verdict="passed")

    if status == "blocked":
        return GuardrailDecision(
            allowed=False,
            status_code=403,
            verdict="blocked",
            error_code="guardrail_blocked",
            message="input blocked by guardrails",
        )

    # Modified or unknown status cannot safely forward original text.
    return GuardrailDecision(
        allowed=False,
        status_code=503,
        verdict=status,
        error_code="guardrail_unavailable",
        message="input guardrail check did not pass",
    )
