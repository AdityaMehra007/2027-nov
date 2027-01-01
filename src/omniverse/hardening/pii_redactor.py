"""PII and credential redaction filter for logs and outbound LLM payloads (L03-29)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("PRIVATE_KEY", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z0-9 ]*PRIVATE KEY-----")),
    ("API_KEY", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("GH_TOKEN", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("AWS_KEY", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GOOGLE_KEY", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")),
    ("BEARER_TOKEN", re.compile(r"(?i)(Bearer\s+)[A-Za-z0-9._~+/=-]{16,}")),
    ("EMAIL", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("IN_PAN", re.compile(r"\b[A-Z]{5}[0-9]{4}[A-Z]\b")),
    ("PHONE", re.compile(r"(?<!\w)(?:\+?\d{1,3}[-.\s]?)?(?:\(\d{2,4}\)[-.\s]?)?\d{10}(?!\w)")),
)
_CARD_CANDIDATE_RE = re.compile(r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)")


@dataclass(frozen=True)
class RedactionResult:
    """Redacted output text and count of scrubbed items."""

    text: str
    redaction_count: int
    categories: tuple[str, ...]


def is_luhn_valid(digits: str) -> bool:
    """Return True if `digits` (13–19 numeric chars) passes the Luhn checksum."""
    cleaned = re.sub(r"\D", "", digits)
    if not (13 <= len(cleaned) <= 19):
        return False
    total = 0
    for idx, ch in enumerate(reversed(cleaned)):
        n = int(ch)
        if idx % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


def redact_text(text: str) -> RedactionResult:
    """Scrub known secret tokens, emails, phone numbers, PANs, and Luhn-valid card numbers."""
    count = 0
    hit_categories: list[str] = []
    out = text

    for category, pattern in _PATTERNS:
        if category == "BEARER_TOKEN":
            def _sub_bearer(match: re.Match[str]) -> str:
                nonlocal count
                count += 1
                if "BEARER_TOKEN" not in hit_categories:
                    hit_categories.append("BEARER_TOKEN")
                return f"{match.group(1)}[REDACTED:BEARER_TOKEN]"

            out = pattern.sub(_sub_bearer, out)
        else:
            def _sub(match: re.Match[str], cat: str = category) -> str:
                nonlocal count
                count += 1
                if cat not in hit_categories:
                    hit_categories.append(cat)
                return f"[REDACTED:{cat}]"

            out = pattern.sub(_sub, out)

    def _sub_card(match: re.Match[str]) -> str:
        nonlocal count
        raw = match.group(0)
        if is_luhn_valid(raw):
            count += 1
            if "CARD" not in hit_categories:
                hit_categories.append("CARD")
            return "[REDACTED:CARD]"
        return raw

    out = _CARD_CANDIDATE_RE.sub(_sub_card, out)
    return RedactionResult(text=out, redaction_count=count, categories=tuple(hit_categories))


def redact_payload(obj: Any) -> Any:
    """Recursively redact strings inside nested dicts, lists, and tuples."""
    if isinstance(obj, str):
        return redact_text(obj).text
    if isinstance(obj, dict):
        return {k: redact_payload(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [redact_payload(v) for v in obj]
    if isinstance(obj, tuple):
        return tuple(redact_payload(v) for v in obj)
    return obj
