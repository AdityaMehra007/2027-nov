"""UTC ISO-8601 structured JSON-lines log formatter with optional PII redaction (L01-20)."""

from __future__ import annotations

import json
import logging
from datetime import UTC, datetime

from omniverse.hardening.pii_redactor import redact_text


class JsonLineFormatter(logging.Formatter):
    """Emit one UTF-8 JSON object per log record with optional secret/PII scrubbing."""

    def __init__(self, *, redact_pii: bool = True) -> None:
        super().__init__()
        self.redact_pii = redact_pii

    def format(self, record: logging.LogRecord) -> str:
        message = record.getMessage()
        if self.redact_pii:
            message = redact_text(message).text
        payload: dict[str, object] = {
            "timestamp": datetime.fromtimestamp(record.created, tz=UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": message,
        }
        if record.exc_info:
            exc_text = self.formatException(record.exc_info)
            payload["exception"] = redact_text(exc_text).text if self.redact_pii else exc_text
        return json.dumps(payload, ensure_ascii=False)


def configure_structured_logging(level: int = logging.INFO, *, redact_pii: bool = True) -> logging.Handler:
    """Attach a `JsonLineFormatter` stream handler to the root logger."""
    handler = logging.StreamHandler()
    handler.setFormatter(JsonLineFormatter(redact_pii=redact_pii))
    root = logging.getLogger()
    root.setLevel(level)
    root.handlers.clear()
    root.addHandler(handler)
    return handler
