"""Domain mathematical & algorithmic kernels for Cosmos-300 Levels 1 through 6."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from omniverse.cosmos300.kernels.level1_infra import LEVEL1_HANDLERS
from omniverse.cosmos300.kernels.level2_alpha import LEVEL2_HANDLERS
from omniverse.cosmos300.kernels.level3_cognitive import LEVEL3_HANDLERS
from omniverse.cosmos300.kernels.level4_beta import LEVEL4_HANDLERS
from omniverse.cosmos300.kernels.level5_frontier import LEVEL5_HANDLERS
from omniverse.cosmos300.kernels.level6_apex import LEVEL6_HANDLERS
from omniverse.cosmos300.models import Project300Spec

DomainResult = tuple[float, bool, dict[str, Any]]
DomainHandler = Callable[[Project300Spec, dict[str, Any]], DomainResult]

DOMAIN_EXECUTORS: dict[str, DomainHandler] = {
    **LEVEL1_HANDLERS,
    **LEVEL2_HANDLERS,
    **LEVEL3_HANDLERS,
    **LEVEL4_HANDLERS,
    **LEVEL5_HANDLERS,
    **LEVEL6_HANDLERS,
}


def execute_domain_kernel(spec: Project300Spec, params: dict[str, Any]) -> DomainResult:
    """Dispatch execution for `spec` to its registered Level/Domain kernel handler."""
    handler = DOMAIN_EXECUTORS.get(spec.domain_code)
    if handler is None:
        raise KeyError(f"No registered kernel handler for domain {spec.domain_code!r}")
    return handler(spec, params)
