"""TDD tests for BM25 morphological stemmer, AgentLoopGuard (L05-29), and lockfile generator (L01-09)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

from omniverse.runtime_guards.bm25_stemmer import (
    build_stemmed_fts_query,
    stem_text,
    stem_token,
)
from omniverse.runtime_guards.loop_guard import (
    AgentLoopGuard,
    LoopLimitExceededError,
)

ROOT = Path(__file__).resolve().parents[1]


def test_bm25_stemmer_normalizes_common_morphological_variants() -> None:
    assert stem_token("payments") == stem_token("payment")
    assert stem_token("issues") == stem_token("issue")
    assert stem_token("forecasting") == stem_token("forecast")
    assert stem_token("categories") == "category"
    assert stem_token("apis") == "api"
    assert stem_text("Payments & Forecasting!") == ["payment", "forecast"]


def test_build_stemmed_fts_query_handles_quotes_and_blanks() -> None:
    assert build_stemmed_fts_query("   ") == ""
    q = build_stemmed_fts_query('payments "weather" forecasting')
    assert q == '"payment"* AND "weather"* AND "forecast"*'


def test_agent_loop_guard_enforces_max_steps_oscillation_and_deadline() -> None:
    now = [100.0]
    guard = AgentLoopGuard(max_steps=4, max_repeat_calls=3, max_seconds=60.0, clock=lambda: now[0])

    guard.record_step("search", {"q": "alpha"})
    guard.record_step("read", {"id": "1"})
    guard.record_step("search", {"q": "beta"})
    assert guard.steps_taken == 3

    with pytest.raises(LoopLimitExceededError, match="max_steps"):
        guard.record_step("read", {"id": "2"})
        guard.record_step("read", {"id": "3"})

    # Repeated identical call oscillation detection.
    osc = AgentLoopGuard(max_steps=10, max_repeat_calls=3, max_seconds=60.0, clock=lambda: now[0])
    osc.record_step("fetch", {"url": "https://a.example"})
    osc.record_step("fetch", {"url": "https://a.example"})
    with pytest.raises(LoopLimitExceededError, match="repeat"):
        osc.record_step("fetch", {"url": "https://a.example"})

    # Wall-clock timeout enforcement.
    timed = AgentLoopGuard(max_steps=10, max_repeat_calls=5, max_seconds=10.0, clock=lambda: now[0])
    now[0] += 11.0
    with pytest.raises(LoopLimitExceededError, match="time budget"):
        timed.record_step("noop", {})


def test_pin_lockfile_script_produces_exact_pins(monkeypatch: pytest.MonkeyPatch) -> None:
    spec = importlib.util.spec_from_file_location("pin_lockfile", ROOT / "scripts" / "ci" / "pin_lockfile.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    class _FakeDist:
        def __init__(self, name: str, version: str) -> None:
            self.metadata = {"Name": name}
            self.version = version

    monkeypatch.setattr(
        mod.md,
        "distributions",
        lambda: [_FakeDist("FastAPI", "0.163.2"), _FakeDist("Pydantic_Core", "2.50.4"), _FakeDist("uvicorn", "0.54.0")],
    )
    lines = mod.render_exact_pins(packages=["fastapi", "uvicorn"])
    assert lines == ["fastapi==0.163.2", "uvicorn==0.54.0"]
