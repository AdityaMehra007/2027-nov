"""PROJECT OMEGA V18B: Global Investments, Asset Universes & Fiduciary Capital OS."""

from __future__ import annotations

from typing import Any

from omniverse.investments_v18b.engine import (
    V18B_VERSION_TAG,
    InvestmentsV18BEngine,
    render_investments_v18b_html,
)
from omniverse.investments_v18b.universe import (
    ASSET_CLASSES_24,
    FINANCIAL_RISK_MODELS_12,
    INVESTMENT_STRATEGIES_16,
    AssetClassSpec,
    FinancialRiskModelSpec,
    InvestmentStrategySpec,
    list_full_investment_universe,
)

_LAZY_PROMPT_EXPORTS = frozenset(
    {
        "compile_portable_v18b_investments_prompt",
        "compile_v18b_investments_prompt",
        "export_v18b_investments_prompt_pack",
    }
)


def __getattr__(name: str) -> Any:
    if name in _LAZY_PROMPT_EXPORTS:
        from omniverse.investments_v18b import prompt_compiler

        return getattr(prompt_compiler, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    "ASSET_CLASSES_24",
    "FINANCIAL_RISK_MODELS_12",
    "INVESTMENT_STRATEGIES_16",
    "V18B_VERSION_TAG",
    "AssetClassSpec",
    "FinancialRiskModelSpec",
    "InvestmentStrategySpec",
    "InvestmentsV18BEngine",
    "compile_portable_v18b_investments_prompt",
    "compile_v18b_investments_prompt",
    "export_v18b_investments_prompt_pack",
    "list_full_investment_universe",
    "render_investments_v18b_html",
]
