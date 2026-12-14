"""PROJECT OMEGA V16B: 24/7/365 Perpetual Multi-Layer Sovereign Operations OS."""

from __future__ import annotations

from typing import Any

from omniverse.perpetual_365.engine import (
    V16B_VERSION_TAG,
    Perpetual365Engine,
    render_perpetual_365_html,
)
from omniverse.perpetual_365.layers import (
    CADENCE_SCHEDULE_24_7_365,
    INFRA_TEMPLATES_247,
    PERPETUAL_LAYERS_12,
    CadenceSpec,
    InfraTemplateSpec,
    PerpetualLayerSpec,
    get_perpetual_architecture_catalog,
)

_LAZY_PROMPT_EXPORTS = frozenset(
    {
        "compile_portable_v16b_perpetual_prompt",
        "compile_v16b_perpetual_prompt",
        "export_v16b_perpetual_prompt_pack",
    }
)


def __getattr__(name: str) -> Any:
    if name in _LAZY_PROMPT_EXPORTS:
        from omniverse.perpetual_365 import prompt_compiler

        return getattr(prompt_compiler, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    "CADENCE_SCHEDULE_24_7_365",
    "INFRA_TEMPLATES_247",
    "PERPETUAL_LAYERS_12",
    "V16B_VERSION_TAG",
    "CadenceSpec",
    "InfraTemplateSpec",
    "Perpetual365Engine",
    "PerpetualLayerSpec",
    "compile_portable_v16b_perpetual_prompt",
    "compile_v16b_perpetual_prompt",
    "export_v16b_perpetual_prompt_pack",
    "get_perpetual_architecture_catalog",
    "render_perpetual_365_html",
]
