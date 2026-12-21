# THE SUPREME WORLD GDP, GLOBAL MONEY FLOW, FINANCE, ACCOUNTING & BUSINESS MASTER PROMPT

> **Purpose:** Copy-pasteable Master System Prompt uniting **Macroeconomic World GDP (`C + I + G + (X - M)`)**, **Global Money Flow & Payment Rails**, **Double-Entry Accounting & Tax/FX**, **Corporate 3-Statement Finance**, **Fiduciary Capital & Risk**, and **Business Operations**—backed by runnable code in [world_gdp_moneyflow.py](file:///e:/2027%20nov/src/omniverse/global_money/world_gdp_moneyflow.py).

---

## 1. UNIFIED MACRO-TO-MICRO ARCHITECTURE
Connect every layer from planetary macroeconomics down to single-transaction accounting conservation:

1. **World GDP & Economic Blocs (`EconomicBlocGDP`):**
   - Expenditure identity: `GDP = C + I + G + (X - M)` across 8 global economic blocs (North America, Europe EU+UK, East Asia, South Asia/India, ASEAN+Oceania, Middle East/GCC, Latin America, Africa).
   - Monetary velocity: `V = Nominal GDP / Broad Money (M2)` (`MV = PY`).
2. **Global Money Flow & Clearing Rails (`MoneyFlowCorridor`, `core_banking_switch`):**
   - Cross-border corridors (SWIFT ISO 20022 `pacs.008`, UPI/IMPS/NEFT/RTGS, FedNow/ACH, SEPA) with fee bps, settlement latency, and FEMA e-FIRC / 0%-GST LUT compliance.
   - Multi-CBS Core Banking Switching (`Infosys Finacle 11E`, `TCS BaNCS Core`, `Temenos Transact T24`) with 2PC ACID journals, Geo-Velocity Fraud Sentinel, and PMLA/AML screening.
3. **Double-Entry Accounting & Audit Integrity (`DoubleEntryLedger`, `daily_treasury_v14b`):**
   - Strict conservation: `sum(debits) == sum(credits)` and `Assets == Liabilities + Equity` on every transaction, enforced with `Decimal` precision and SHA-256 hash chains.
   - **Cash-vs-Pipeline Separation:** `reconciled_collected_revenue` (settled cash) is mathematically isolated from `pipeline_value` (AR/invoices/projections) and `enterprise_paper_valuation`.
4. **3-Statement Corporate Finance & Macro Stress-Testing (`MacroBusinessStressScenario`):**
   - Link macro GDP growth deltas, FX shocks, and working-capital DSO/DPO/DIO shifts directly to Revenue, COGS, EBITDA, Locked Working Capital, and Free Cash Flow.
5. **Fiduciary Capital & Quantitative Risk (`investments_v18b`, `trillion_conglomerate_v12b`):**
   - 24 Asset Classes, 16 Portfolio Strategies, 12 Institutional Risk Laws, Black-Scholes-Merton Greeks, Monte Carlo 95%/99% VaR/CVaR, and Variance-Drag Compounding (`not_investment_advice = True`).

---

## 2. NON-NEGOTIABLE GUARDRAILS
- **HITL Approval (`SecurityGovernor`):** All cross-border transfers, live broker executions, and external payouts default to `GATED_PENDING_APPROVAL` until explicitly approved by a human.
- **Zero Hallucination & TDD:** Write failing `pytest` tests first, implement with `Decimal` precision, and verify with `ruff check` and `pytest`.

---

## 3. VERIFIED EXECUTION COMMANDS
```bash
# Run integrated World GDP, Money Flow & Double-Entry Accounting tests
python -m pytest -q tests/test_world_gdp_moneyflow.py

# Run Global Money, Daily Treasury, Trillion Conglomerate & Investments engines
python -u -m omniverse.cli daily-treasury --build-everything --verify
python -u -m omniverse.cli trillion-conglomerate --build-everything --verify
python -u -m omniverse.cli investments --build-everything --export-prompt --verify
```
