# 0009. THE GLOBAL MONEY ENGINE — Bengaluru-to-Global Unit-Economics, Benchmark, Automation & Financial Ledger OS

- **Status**: Accepted
- **Date**: 2026-12-02
- **Deciders**: OmniVerse Architecture Council

## Context

The user supplied **THE GLOBAL MONEY ENGINE** specification (Sections 1–15 and Deliverables 1–10) targeting a practical, lean, laptop-first path from ₹1/day to ₹1,00,000/day in repeatable **Net Profit** (not vanity revenue or paper valuation), anchored to a starting profile in **Bengaluru, Karnataka, India** (BBA in International Business, combining stable professional/employment cash flow with high-ROI B2B/AI/operations execution, India + Global expansion, and responsible human-gated automation).

An audit of existing workspace modules in `e:\2027 nov` (`src/omniverse/modules/bangalore/salary_benchmarking.py`, `src/omniverse/modules/opportunity/engine.py`, `src/omniverse/omega_atlas/financial_engine.py`, `src/omniverse/omega_atlas/goals_engine.py`, `src/omniverse/omega_atlas/automation_suite.py`) and the sibling `e:\anti` workspace (`global_money_architecture_engine.py`, `omni_sector_money_machine.py`, `omnimoney/omnimoney_engine.py`, `omnimoney/scoring_system.py`, `omnimoney/invoicing_engine.py`) identified specific gaps:
1. **No ₹1 → ₹1,00,000/Day Net-Profit Ladder Calculator (Levels 1–11):** Existing engines lacked Low/Base/High CFO unit economics solving exact required customers, transactions, AOV, COGS, fixed opex, working capital cycle, CAC/LTV, payback period, and taxes while enforcing strict separation between Revenue, Gross Profit, Operating Profit, Net Profit, Cash Flow, Owner's Draw, Valuation, and ARR.
2. **Legacy FY24 Tax Slabs vs. FY 2025-26 / 2026-27 India New Tax Regime:** `salary_benchmarking.py` used the pre-Budget-2025 ₹7L rebate threshold rather than the current ₹12L Section 87A rebate (₹12.75L salaried with ₹75k standard deduction), marginal relief, Section 44ADA presumptive taxation, Section 115BAA (25.168% corporate rate), and GST thresholds.
3. **Vanity / Unverified Metrics in Sibling Scripts:** `e:\anti/omnimoney/scoring_system.py` hardcoded `100.0` composite scores without live formulaic auditability, and `global_money_architecture_engine.py` modeled macro trillion-dollar capital pools rather than individual unit economics and speed-to-first-rupee execution.
4. **Missing Unified Deliverables 1–10 Engine:** Needed a deterministic package unifying all 6 Income Universes (A–F), 3 Geographies (Bengaluru, India, Global), a multi-country/multi-role Global Income Benchmark Database, 0–100 Opportunity Ranking with 10 filter lenses + explicit Weak/Rejected Ideas Audit, 7-Stage & 7d/30d/90d/6m/12m Roadmaps, all 24 Business-Ops Automation Workflows with n8n JSONs and `SecurityGovernor` HITL gates, and a SQLite-backed Daily/Weekly/Monthly/Annual Financial Dashboard.

## Decision

1. **Preserve Existing Systems (`ADR-0008` / `AGENTS.md` compliance):** Keep `src/omniverse/modules/bangalore/salary_benchmarking.py`, `src/omniverse/omega_atlas/*`, and existing routes intact so zero existing tests regress.
2. **Modular `src/omniverse/global_money/` Subsystem:** Implement single-purpose, strictly typed modules following `GLOSSARY.md` conventions (**Reconciled Collected Revenue** vs **Pipeline Value**, **Autonomous Tasks** vs **Gated Operations**):
   - `models.py` — Canonical schemas, Levels 1–11, 6 Universes, 3 Geographies, Evidence/Data-Basis tags.
   - `tax_fx.py` — FY 2025-26 / 2026-27 New Tax Regime (with Section 87A ₹12L rebate & marginal relief), Section 44ADA, Section 115BAA, GST threshold/LUT checks, and FX/PPP comparators.
   - `calculator.py` — 11-Level Daily Net Profit & CFO Unit Economics Engine (Low/Base/High scenarios, reverse target solver, negative-margin guardrails).
   - `universe_and_geo.py` — Complete 6-Universe Money Map (74 mechanisms) & 3-Market Analysis (Bengaluru, India, Global).
   - `benchmarks.py` — Global Income & Compensation Benchmark Database across 16 occupation personas and 11 geographies with sources, confidence ratings, and take-home math.
   - `opportunities.py` — 0–100 Ranked Opportunity Database, all 10 Section-7 filter lenses, and Rejected Ideas Audit.
   - `roadmap_and_ops.py` — 7 Execution Stages, 7d/30d/90d/6m/12m Personal Roadmap (Bengaluru BBA IB profile), Portfolio Strategy, Daily Operating System, and First Revenue Action Plan.
   - `automation.py` — All 24 Business-Ops Workflows with error handling, cost/maintenance estimates, import-ready n8n JSONs, and `OmegaSecurityPlane` / `SecurityGovernor` HITL approval gates.
   - `dashboard.py` — SQLite Financial Ledger (`data/global_money_engine.db` via `open_sqlite`) computing Daily, Weekly, Monthly, and Annual metrics + interactive HTML Financial Cockpit.
   - `deliverables.py` — Materializer exporting Deliverables 1–10 Markdown pack (`docs/global_money_engine/`), JSON bundle, 24 n8n JSONs, and standalone HTML dashboard (`dist/global_money_engine/`).
3. **Platform Exposure & Red-Green TDD:** Expose via FastAPI (`/api/v1/money-engine/*` and `/money-engine`), CLI (`global-money`), and `OmniverseMCPServer` tools, verified under strict Red-Green-Refactor `pytest` discipline.

## Consequences

- **Positive:** Unifies real CFO unit economics, grounded Bengaluru/India/Global benchmarks, responsible human-gated automation, and a working accounting ledger inside `e:\2027 nov` without breaking existing modules.
- **Neutral / Trade-offs:** Benchmark figures and FX rates reflect December 2026 snapshot references (`data_basis` and `as_of_date` explicitly stamped) and require periodic refresh + qualified CA/CS verification for statutory tax/FEMA filings.
