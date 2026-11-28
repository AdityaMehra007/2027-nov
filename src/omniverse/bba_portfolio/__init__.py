"""BBA Interview Domination Portfolio Suite & V2,000,000,000.0 Past-Present-Future Career OS."""

from omniverse.bba_portfolio.analytics_builder import (
    compute_all_project_analytics,
    materialize_datasets_and_sqlite,
)
from omniverse.bba_portfolio.builder import BBAPortfolioEngine
from omniverse.bba_portfolio.catalog import (
    APTITUDE_FORMULAS_25,
    BBA_12_PROJECTS,
    BEHAVIORAL_STAR_BANK_30,
    CASE_AND_GUESSTIMATE_BANK,
    FLAGSHIP_COMPANY_PLAYBOOKS,
    GD_TOPIC_BRIEFS,
    MASTER_AI_PROMPTS_25,
    OUTREACH_TEMPLATES_10,
    PAST_PRESENT_FUTURE_MATRIX,
    TECHNICAL_QA_BANK,
    get_company_battle_brief,
    list_target_companies,
)
from omniverse.bba_portfolio.portfolio_site import render_bba_portfolio_console_html
from omniverse.bba_portfolio.prompt_compiler import (
    BBA_PROMPT_VERSION_TAG,
    compile_bba_master_prompt,
    export_bba_master_prompt_pack,
)

__all__ = [
    "APTITUDE_FORMULAS_25",
    "BBA_12_PROJECTS",
    "BBA_PROMPT_VERSION_TAG",
    "BBAPortfolioEngine",
    "BEHAVIORAL_STAR_BANK_30",
    "CASE_AND_GUESSTIMATE_BANK",
    "FLAGSHIP_COMPANY_PLAYBOOKS",
    "GD_TOPIC_BRIEFS",
    "MASTER_AI_PROMPTS_25",
    "OUTREACH_TEMPLATES_10",
    "PAST_PRESENT_FUTURE_MATRIX",
    "TECHNICAL_QA_BANK",
    "compile_bba_master_prompt",
    "compute_all_project_analytics",
    "export_bba_master_prompt_pack",
    "get_company_battle_brief",
    "list_target_companies",
    "materialize_datasets_and_sqlite",
    "render_bba_portfolio_console_html",
]
