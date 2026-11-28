# 0007. BBA Interview Portfolio Suite & Past-Present-Future Career OS (`V2,000,000,000.0`)

- **Status**: Accepted
- **Date**: 2026-11-28
- **Deciders**: OmniVerse Architecture Council

## Context

Following `ADR-0006` (`src/omniverse/omega_atlas/`), a BBA graduate targeting Fortune 500 Multinational Corporations (MBB, Wall Street banks, Big 4, Big Tech, Global Capability Centers, FMCG) and high-growth startups requires verifiable, interview-ready Proof-of-Work deliverables alongside an exhaustive Past-Present-Future preparation and prompt system. Static guides alone cannot be opened as live spreadsheets, slide decks, SQL databases, or interactive consoles during interviews.

## Decision

Implement `src/omniverse/bba_portfolio/` as a modular, zero-duplication suite composing cleanly with `TOP_1000_COMPANIES`, `CareerHubTruthService`, `VentureStudioEngine`, `MathSimulationLab`, and `OmegaSecurityPlane`:

1. **Catalog & Warfare Engine (`catalog.py`)**: Defines all 12 domain projects (`PRJ-01`..`PRJ-12`), the 12-domain Past (1900–2015) → Present (2016–2026) → Future (2027–2050+) evolution matrix, 100 flagship BBA company cracking playbooks bridged across `TOP_1000_COMPANIES` (500+ MNCs & Startups), and the 6-round Interview Warfare bank (25 aptitude formulas, 50 GD topics, 20 worked cases/guesstimates, 120+ technical Q&As, 30 STAR stories, 10 outreach templates, and 25 mega AI prompts).
2. **Quantitative Analytics & SQL Engine (`analytics_builder.py`)**: Generates deterministic CSV datasets (`SIMULATED_PORTFOLIO_DATASET`), loads them into SQLite (`bba_analytics.db`), writes runnable `.sql` audit packs, and executes real NumPy/Pandas/SciPy/scikit-learn computations (integrated 3-statement + DCF, BvA price/volume variance, Logistic Regression Credit Risk PD/NPA simulation, RFM + CLV:CAC, 5-model Marketing Attribution, VoC aspect sentiment, M/M/1 queueing & Pareto fulfillment, ABC-XYZ + EOQ + Exponential Smoothing, SEA Market Entry, ERP 5Y NPV/Payback, HR attrition ROI, and Pre-Seed unit economics).
3. **Real Document Generators (`workbooks.py`, `decks_and_memos.py`)**: Materializes 12 formula-driven OpenPyXL `.xlsx` workbooks (verified live Excel formulas, Balance Sheet zero-check, native charts), 3 `python-pptx` executive slide decks (CMO Retention, McKinsey Market Entry, Sequoia Pre-Seed Pitch), and 11 ReportLab `.pdf` executive memos, BRDs, cheat sheets, and Proof-of-Work ATS Resume.
4. **Master Prompt Compiler & Interactive Showcase (`prompt_compiler.py`, `portfolio_site.py`, `builder.py`)**: Compiles `V2,000,000,000.0-BBA-SOVEREIGN-PAST-PRESENT-FUTURE-OMNIVERSE` in Markdown and ElementTree-verified XML, builds standalone offline HTML showcase (`bba_portfolio_suite/index.html`), and integrates with FastAPI (`/api/v1/bba/*`, `/bba-portfolio`), MCP tools, and CLI (`bba-portfolio`) without breaking existing suites or violating Candidate Truth Layer policies.
