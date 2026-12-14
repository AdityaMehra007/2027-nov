"""PROJECT OMEGA V17B: Supreme Hacker, Developer & Everything Sovereign Omniverse OS."""

from __future__ import annotations

from typing import Any

from omniverse.hacker_dev_ultimate.corpus import (
    HYPER_PILLARS_16,
    PY_SCRATCH_KERNELS_9,
    WORKSPACE_DEV_CORPORA_22,
    DevCorpusEntry,
    HyperPillarSpec,
    ScratchKernelSpec,
    evaluate_ethical_guard,
    scan_hacker_dev_corpus,
)
from omniverse.hacker_dev_ultimate.engine import (
    V17B_VERSION_TAG,
    HackerDevUltimateV17BEngine,
    render_hacker_dev_v17b_html,
)

_LAZY_PROMPT_EXPORTS = frozenset(
    {
        "compile_portable_v17b_prompt",
        "compile_v17b_hacker_dev_prompt",
        "export_v17b_hacker_dev_prompt_pack",
    }
)


def __getattr__(name: str) -> Any:
    if name in _LAZY_PROMPT_EXPORTS:
        from omniverse.hacker_dev_ultimate import prompt_compiler

        return getattr(prompt_compiler, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    "HYPER_PILLARS_16",
    "PY_SCRATCH_KERNELS_9",
    "V17B_VERSION_TAG",
    "WORKSPACE_DEV_CORPORA_22",
    "DevCorpusEntry",
    "HackerDevUltimateV17BEngine",
    "HyperPillarSpec",
    "ScratchKernelSpec",
    "compile_portable_v17b_prompt",
    "compile_v17b_hacker_dev_prompt",
    "evaluate_ethical_guard",
    "export_v17b_hacker_dev_prompt_pack",
    "render_hacker_dev_v17b_html",
    "scan_hacker_dev_corpus",
]
