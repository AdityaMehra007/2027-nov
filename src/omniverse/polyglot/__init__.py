"""OMEGA POLYGLOT OS — Unified Multi-Language Toolchain Discovery, Compilation & Parity Engine."""

from omniverse.polyglot.polyglot_engine import (
    POLYGLOT_VERSION_TAG,
    PolyglotBuildEngine,
    render_polyglot_html,
)
from omniverse.polyglot.toolchain_registry import discover_language_catalog

__all__ = [
    "POLYGLOT_VERSION_TAG",
    "PolyglotBuildEngine",
    "discover_language_catalog",
    "render_polyglot_html",
]
