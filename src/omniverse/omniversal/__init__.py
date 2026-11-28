"""Omniversal V100,000,000.0 Package: Academy-100, Problems-100, Macro Markets & Omega-100."""

from omniverse.omniversal.academy_100 import ACADEMY_100_UNIVERSITIES, list_universities
from omniverse.omniversal.macro_markets import (
    GLOBAL_MACRO_REFERENCE_POOLS_TRILLIONS_USD,
    MARKET_PILLARS_SUMMARY,
    GlobalMacroMarketsEngine,
)
from omniverse.omniversal.models import (
    OmegaProjectSpec,
    ProblemSolutionSpec,
    UniversityProfile,
)
from omniverse.omniversal.omega_100 import (
    OMEGA_100_CATALOG,
    Omega100Engine,
    materialize_omega_100,
)
from omniverse.omniversal.omega_prompt_compiler import (
    compile_omega_codex_prompt,
    export_omega_codex_pack,
)
from omniverse.omniversal.problems_solutions import (
    GLOBAL_PROBLEMS_100,
    search_problems_solutions,
    verify_problem_solution,
)

__all__ = [
    "ACADEMY_100_UNIVERSITIES",
    "GLOBAL_MACRO_REFERENCE_POOLS_TRILLIONS_USD",
    "GLOBAL_PROBLEMS_100",
    "MARKET_PILLARS_SUMMARY",
    "OMEGA_100_CATALOG",
    "GlobalMacroMarketsEngine",
    "Omega100Engine",
    "OmegaProjectSpec",
    "ProblemSolutionSpec",
    "UniversityProfile",
    "compile_omega_codex_prompt",
    "export_omega_codex_pack",
    "list_universities",
    "materialize_omega_100",
    "search_problems_solutions",
    "verify_problem_solution",
]
