"""PROJECT OMEGA V14B: Global Incomes, Outcomes (Past/Present/Future) & Daily Treasury OS."""

from __future__ import annotations

from typing import Any

from omniverse.daily_treasury_outcomes.catalog import (
    INCOMES_EVOLUTION_18,
    OUTCOMES_MATRIX_18,
    IncomeEraArchetype,
    OutcomeModel,
    list_all_global_incomes_and_outcomes,
    list_incomes_evolution_18,
    list_outcomes_matrix_18,
)
from omniverse.daily_treasury_outcomes.engine import (
    V14B_VERSION_TAG,
    DailyTreasuryOutcomesEngine,
    render_daily_treasury_html,
)

_LAZY_PROMPT_EXPORTS = frozenset(
    {
        "compile_standalone_portable_incomes_outcomes_prompt",
        "compile_v14b_daily_treasury_prompt",
        "export_v14b_daily_treasury_prompt_pack",
    }
)


def __getattr__(name: str) -> Any:
    if name in _LAZY_PROMPT_EXPORTS:
        from omniverse.daily_treasury_outcomes import prompt_compiler

        return getattr(prompt_compiler, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    "INCOMES_EVOLUTION_18",
    "OUTCOMES_MATRIX_18",
    "V14B_VERSION_TAG",
    "DailyTreasuryOutcomesEngine",
    "IncomeEraArchetype",
    "OutcomeModel",
    "compile_standalone_portable_incomes_outcomes_prompt",
    "compile_v14b_daily_treasury_prompt",
    "export_v14b_daily_treasury_prompt_pack",
    "list_all_global_incomes_and_outcomes",
    "list_incomes_evolution_18",
    "list_outcomes_matrix_18",
    "render_daily_treasury_html",
]
