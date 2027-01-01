"""Tests for structured JSON-lines logging (L01-20) and CycloneDX 1.5 SBOM generator (L03-16)."""

from __future__ import annotations

import importlib.util
import json
import logging
from pathlib import Path

from omniverse.hardening.structured_logging import JsonLineFormatter

ROOT = Path(__file__).resolve().parents[1]


def _load_sbom():
    spec = importlib.util.spec_from_file_location("generate_sbom", ROOT / "scripts" / "ci" / "generate_sbom.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_json_line_formatter_emits_utc_iso_and_redacts_secrets() -> None:
    formatter = JsonLineFormatter(redact_pii=True)
    record = logging.LogRecord(
        name="omniverse.test",
        level=logging.INFO,
        pathname=__file__,
        lineno=10,
        msg="Connected for user %s with key %s",
        args=("alice@example.com", "sk-abcdefghijklmnopqrstuvwxyz123456"),
        exc_info=None,
    )
    rendered = formatter.format(record)
    parsed = json.loads(rendered)
    assert parsed["level"] == "INFO"
    assert parsed["logger"] == "omniverse.test"
    assert "T" in parsed["timestamp"] and parsed["timestamp"].endswith("+00:00")
    assert "alice@example.com" not in parsed["message"]
    assert "sk-abcdefghijklmnopqrstuvwxyz123456" not in parsed["message"]


def test_generate_cyclonedx_sbom_is_deterministic(tmp_path: Path) -> None:
    (tmp_path / "pyproject.toml").write_text(
        '[project]\nname = "demo"\nversion = "0.1.0"\ndependencies = ["pydantic>=2.7.0", "fastapi>=0.115.0"]\n',
        encoding="utf-8",
    )
    sbom_mod = _load_sbom()
    first = sbom_mod.generate_cyclonedx_sbom(tmp_path, include_installed=False)
    second = sbom_mod.generate_cyclonedx_sbom(tmp_path, include_installed=False)
    assert first == second
    assert first["bomFormat"] == "CycloneDX"
    assert first["specVersion"] == "1.5"
    names = [c["name"] for c in first["components"]]
    assert names == ["fastapi", "pydantic"]
