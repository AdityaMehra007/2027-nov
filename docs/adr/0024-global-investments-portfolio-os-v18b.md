# ADR-0024: PROJECT OMEGA V18B (`V18,000,000,000.0`) — GLOBAL INVESTMENTS, ASSET UNIVERSES & FIDUCIARY CAPITAL OS

- **Status**: Accepted
- **Date**: 2026-12-08
- **Lineage**: Sits at the Wealth & Capital Allocation Crown atop `ADR-0002`..`ADR-0023` (`V1B`..`V17B`), composing `omniverse.modules.intelligence` (`Backtester`, Monte Carlo VaR/CVaR, `DerivativesEngine` Black-Scholes Greeks), `omniverse.global_money` (`tax_fx`, `PROFIT_LADDER_LEVELS`), and `omniverse.daily_treasury_outcomes` (`DailyTreasuryOutcomesEngine`).

## Decision
Build `src/omniverse/investments_v18b/` (`universe.py`, `engine.py`, `prompt_compiler.py`) plus FastAPI (`/investments`, `/api/v1/investments/*`), MCP tools (`91`/`93`), resource (`omniverse://investments`), prompt (`supreme_v18b_investments`), Skill `#41` (`global-investments-os`), Nexus console (`/investments`), `BuildEverythingOrchestrator` stage `investments_v18b`, and CLI `investments`:
1. **Past/Present/Future Investment Universe (`universe.py`):**
   - `24` Asset Classes (`INV-01`..`INV-24`) across Fixed Income, Global Equities, Real Assets/REITs/Gold, Private Business/Venture/TReDS, Commodities/Derivatives/RWA, and Human/IP Capital (`speculative_guarantee == False`).
   - `16` Institutional Portfolio & Capital Allocation Strategies (`STRAT-01`..`STRAT-16`: Core-Satellite Indexing, All-Weather Risk Parity, Black-Litterman, Barbell, Fractional Kelly, Moat FCF, Tax-Loss Harvesting, FX Purchasing-Power Hedge, etc.).
   - `12` Risk & Ruin Avoidance Models (`RISK-01`..`RISK-12`: Sequence-of-Returns, Variance Drag $r - \frac{1}{2}\sigma^2$, Monte Carlo CVaR, Concentration, Fee/Tax Drag, Leverage Blowup, Counterparty Solvency).
2. **Quantitative Portfolio & Safe Paper-Rebalance Engine (`engine.py`):**
   - Deterministic asset allocation with mandatory Emergency Runway & Tax Escrow ordering, `LOW`/`BASE`/`HIGH` compounding paths incorporating geometric variance drag, `Backtester` Sharpe + `95%/99% VaR/CVaR`, and `DerivativesEngine` protective hedge pricing.
   - Hash-chained SQLite `WAL` `SANDBOX_PAPER_REBALANCE` (`investments_v18b.db`), `24` runnable asset simulator scripts (`assets/*.py`), interactive `/investments` War Room HTML, Blueprint, Dossier & SHA-256 Manifest.
3. **Supreme `V18B` Mega & Portable Prompts (`prompt_compiler.py`):**
   - Full `V18B` Prompt (`V18,000,000,000.0-GLOBAL-INVESTMENTS-PORTFOLIO-OS-OMNIVERSE`, strictly larger than `V17B`: `>= 4.00 MB` MD, `>= 13.40 MB` valid XML).
   - Clean Portable Global Investments & Fiduciary Allocation Prompt (`prompts/THE_CLEAN_PORTABLE_V18B_INVESTMENTS_PROMPT.md`).

## Non-Negotiable Invariants
1. Explicitly labeled `EDUCATIONAL_QUANT_AND_PORTFOLIO_MODEL_ONLY` (`not_investment_advice = True`, `guaranteed_returns_offered = False`).
2. Keep `Reconciled Collected Revenue` (`INR 0.00` pre-settlement) and live broker balances strictly isolated from `PAPER_SIMULATION` rebalances and `Pipeline Value`.
3. Enforce `SecurityGovernor` (`PendingActionsQueue`) HITL approval (`GATED_PENDING_APPROVAL`) before any live broker order, transfer, or client execution.
