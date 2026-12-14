"""PROJECT OMEGA V12B — Trillion Conglomerate, Global Paperwork, Research Papers & Market Pricing OS."""

from omniverse.trillion_conglomerate.catalog import (
    GLOBAL_MARKETS_PRICING_20,
    GLOBAL_PAPERWORK_CORPUS_18,
    RESEARCH_PAPERS_16,
    GlobalMarketPricingSpec,
    PaperworkInstrument,
    ResearchPaperSpec,
    list_global_markets_pricing,
    list_global_paperwork_corpus,
    list_research_papers_corpus,
)
from omniverse.trillion_conglomerate.engine import (
    TrillionConglomerateEngine,
    render_trillion_conglomerate_html,
)
from omniverse.trillion_conglomerate.prompt_compiler import (
    V12B_VERSION_TAG,
    compile_standalone_portable_conglomerate_prompt,
    compile_v12b_trillion_prompt,
    export_v12b_trillion_prompt_pack,
)

__all__ = [
    "GLOBAL_MARKETS_PRICING_20",
    "GLOBAL_PAPERWORK_CORPUS_18",
    "RESEARCH_PAPERS_16",
    "V12B_VERSION_TAG",
    "GlobalMarketPricingSpec",
    "PaperworkInstrument",
    "ResearchPaperSpec",
    "TrillionConglomerateEngine",
    "compile_standalone_portable_conglomerate_prompt",
    "compile_v12b_trillion_prompt",
    "export_v12b_trillion_prompt_pack",
    "list_global_markets_pricing",
    "list_global_paperwork_corpus",
    "list_research_papers_corpus",
    "render_trillion_conglomerate_html",
]
