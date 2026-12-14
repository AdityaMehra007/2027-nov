---
name: global-investments-os
description: Operates PROJECT OMEGA V18B (V18,000,000,000.0): Complete Past/Present/Future Investment Universe (24 Asset Classes, 16 Strategies, 12 Quantitative Risk Laws), Variance-Drag Compounding & Monte Carlo VaR/Greeks, Hash-Chained Paper Portfolio Rebalances, /investments War Room & V18B + Portable Master Prompts under strict SecurityGovernor HITL gates and zero guaranteed returns.
---

# PROJECT OMEGA V18B — GLOBAL INVESTMENTS & FIDUCIARY CAPITAL OS (`global-investments-os`)

## Capabilities
1. **Past / Present / Future Asset Universe (`universe.py`):** Maps `24` Asset Classes (`INV-01`..`INV-24`), `16` Portfolio Strategies (`STRAT-01`..`STRAT-16`), and `12` Institutional Risk Laws (`RISK-01`..`RISK-12`), explicitly non-advisory (`not_investment_advice = True`, `guaranteed_returns_offered = False`).
2. **Quantitative Portfolio Math & Paper Rebalancing (`engine.py`):** Computes variance-drag-adjusted `LOW`/`BASE`/`HIGH` compounding paths, composes `Backtester` (`Sharpe`, `95%/99% VaR`, `CVaR`) & `DerivativesEngine` (Black-Scholes protective put reference), runs hash-chained SQLite WAL `PAPER_SIMULATION` rebalances keeping `Reconciled Collected Revenue = INR 0.00` pre-settlement, and gates live broker execution behind `SecurityGovernor` (`GATED_PENDING_APPROVAL`).
3. **Full Suite & Dual Prompt Export (`prompt_compiler.py`):** Materializes `24` runnable asset simulator scripts (`assets/*.py`), `investments_v18b.db`, `/investments` HTML War Room, portable fiduciary prompt, and `V18B` Master Prompt pack.

## Standard CLI & Script Execution
```bash
python -u .agents/skills/global-investments-os/scripts/run_skill.py
python -u -m omniverse.cli investments --build-everything --export-prompt --verify
```
