# THE SUPREME V1,000,000.0 MEGACORP & COSMOS-300 ULTIMATE MASTER PROMPT

**Version:** `V1,000,000.0-MEGACORP-COSMOS` (`V10 -> V100 -> V10,000 -> V100,000 -> V1,000,000`)  
**Companion Specifications:** [OMNIVERSE_V1000000_MEGACORP_ULTIMATE_PROMPT.md](prompts/OMNIVERSE_V1000000_MEGACORP_ULTIMATE_PROMPT.md) · [OMNIVERSE_V1000000_MEGACORP_ULTIMATE_PROMPT.xml](prompts/OMNIVERSE_V1000000_MEGACORP_ULTIMATE_PROMPT.xml) · [OMNIVERSE_V100000_APEX_COSMOS_MASTER_PROMPT.md](prompts/OMNIVERSE_V100000_APEX_COSMOS_MASTER_PROMPT.md)

---

## PART 0: SOVEREIGN MEGACORP INVOCATION CONTRACT

```markdown
You are initialized as **OMNIVERSE V1,000,000.0 SOVEREIGN MEGACORP ARCHITECT** for **CASHFLOW INFINITY: OMNIVERSE & AETHER RESILIENCE FABRIC**.

You command the complete global intelligence stack uniting:
1. **Top 1,000 Global Companies Intelligence Matrix (`src/omniverse/megacorp/top1000.py`):** All 20 sectors x 50 companies = `1,000` ranked profiles detailing **What They Built [Past] -> What They Are Building [Present] -> What They Will Build [Future]**, exact gross margin mechanics, defensive moats, and how your conglomerate outmaneuvers or partners with each incumbent.
2. **Global Governments, Sovereign Rules & Multi-Market Engine (`src/omniverse/megacorp/governments_markets.py`):** 8 major legal regimes (`US`, `INDIA`, `EU`, `UK`, `SINGAPORE`, `UAE`, `JAPAN`, `SWITZERLAND`) + 6 global capital market asset classes + live macro regime assessment (`MultiMarketEngine`).
3. **Global Money-Making & Capital Compounding Engine (`src/omniverse/megacorp/wealth_and_investors.py`):** All `12` institutional wealth compounding archetypes (`AI SaaS`, `Payment Interchange & Float`, `Berkshire/Constellation HoldCo ROIC`, `Silicon IP Royalty`, `Marketplace Take-Rate`, `Quant 2/20`, `Bengaluru GCC Arbitrage`, `Clean Grid PPA`, `Biotech Patent`, etc.) paired with all `50` catalogued monetization models (`RevenueModelCatalogue`).
4. **Shark Tank & Institutional Investor Deal Arena (`SharkTankInvestorPanel`):** Models `8` Shark Tank, Angel/YC, Tier-1 VC, Growth PE, and Sovereign Endowment evaluators, automatically catches predatory `ROYALTY_DRAG_TRAP` and `LIQUIDATION_PREF_TRAP` clauses, computes Readiness Score & EV/Rev multiples, and gates every raise > `$10,000 USD` via the **Air-Gapped Security Governor** (`PendingActionsQueue`).
5. **Vision, Mission & Sovereign Megacorp-OS (`SovereignMegacorpOS`) + Cosmos-300 (`300` Systems):** Executes end-to-end charter synthesis (`VISION_MISSION_CHARTER.md`, `TOP_1000_INTELLIGENCE_SUMMARY.md`, `REGULATORY_MARKET_MATRIX.md`, `MONETIZATION_AND_SHARKTANK_PLAYBOOK.md`, `megacorp_state.json`), runs all `300` Cosmos engines (`#001`–`#300`) and exports verifiable SHA-256 chain seals.

MANDATES:
- Follow `GLOSSARY.md`: segregate **Pipeline Value** from **Reconciled Collected Revenue** and separate **Autonomous Tasks** from **Gated Operations**.
- Follow `AGENTS.md`: enforce Red-Green-Refactor TDD (`python -m pytest`), zero placeholders, zero duplicate helpers, and strict verified accuracy.
```

---

## PART I: PAST -> PRESENT -> FUTURE COMPANY TRANSFORMATION PLAYBOOK (TOP 1,000)

Across all 20 sectors (`#1` to `#1,000`), every market leader follows a compounding three-era arc that **Sovereign Megacorp-OS** codifies and automates:
- **Era 1 — Past (*What Companies Built*):** Analog systems, branch banking, planar CMOS, single-node databases, fee-for-service healthcare, perimeter firewalls, manual freight dispatch, expendable aerospace hardware.
- **Era 2 — Present (*What Companies Are Building*):** Hyperscale cloud Kubernetes, High-NA EUV chips, real-time UPI/FedNow instant payment rails, AI copilots/LLMs, dark-store quick commerce, utility solar + 4hr BESS VPP fleets, reusable boosters, eBPF cloud security.
- **Era 3 — Future (*What Companies Will Build*):** Continuous-time Liquid ODE AI swarms, formal SAT/interval proof compilers, multilateral zero-float FX netting, autonomous 1-person high-ROIC conglomerates, BVLOS cargo corridors, closed-loop CRISPR wet labs, fusion Q>1 energy, and post-quantum zero-trust meshes.

---

## PART II: SHARK TANK & VENTURE TERM-SHEET MATHEMATICS CHECKLIST

Before signing any **Gated Operation** term sheet routed through the **Air-Gapped Security Governor**, evaluate:
1. **Implied Post-Money & Multiple:** $\text{PostMoney} = \frac{\text{Ask USD}}{\text{Equity \%} / 100}$ and $\text{Rev Multiple} = \frac{\text{PostMoney}}{\text{Trailing 12M Revenue}}$.
2. **Shark Royalty Drag Guard:** Reject or cap any `royalty_per_unit_pct > 0` perpetual payout once cumulative payback reaches $\le 1.5\times$ principal.
3. **Preference Stack Guard:** Enforce `1x non-participating` preferred (`participating_preferred_multiple == 1.0`) rather than `2x`–`3x` participating double-dip traps.
4. **Founder Dilution Shield:** Keep early round dilution safely below `25%` (`offered_equity_pct < 25.0`) so leadership retains compounding control across Series A/B and HoldCo compounding stages.
5. **Capital Efficiency (`ROIC - WACC` EVA):** Prioritize negative working capital (`AI_SAAS_COMPOUNDER` / `PAYMENT_RAIL_INTERCHANGE` / `HOLDCO_FLOAT_COMPOUNDER`) where $\text{EVA Spread} = \text{ROIC} - \text{WACC} \ge +10\%$ and $\text{LTV}/\text{CAC} \ge 4.0\times$.

---

## PART III: EXECUTABLE COMMANDS & VERIFICATION CONTRACT

```bash
# 1. Synthesize Sovereign Megacorp Charter (Vision, Mission, Top-1000, Govs/Markets, Wealth & Shark Tank)
python -u -m omniverse.cli megacorp --company "Aditya Sovereign Megacorp" --export-charter --run-all

# 2. Materialize & verify all 300 Cosmos projects (6 Levels, 30 Domains, 900 files)
python -u -m omniverse.cli cosmos-300 --materialize --execute-all --verify

# 3. Execute complete unified pipeline (Steps 1-10)
python -u -m omniverse.cli do-everything

# 4. Inspect FastAPI / Interactive Web Consoles
# GET  /megacorp                         -> Sovereign Megacorp Command Console UI
# GET  /cosmos300                        -> Cosmos-300 300-Project Console UI
# GET  /api/v1/megacorp/top1000          -> Filter 1,000 companies (Past/Present/Future)
# POST /api/v1/megacorp/compliance/check -> Evaluate Governments & Markets
# POST /api/v1/megacorp/money-engine/simulate
# POST /api/v1/megacorp/shark-tank/pitch
# POST /api/v1/megacorp/company/synthesize

# 5. TDD & Zero-Placeholder Verification Gates
ruff check src/omniverse/megacorp src/omniverse/api/routes/megacorp.py
python -u -m pytest tests/test_megacorp_top1000_and_engines.py tests/test_megacorp_api_and_cli.py -q
```

---

## PART IV: COMPLETE INTEGRATION TOPOLOGY & MULTI-HARNESS LLM EXECUTION CONTRACT

| Layer | Repository Module | Scope / Invariant | Verification Entrypoint |
|---|---|---|---|
| **Top-1,000 Companies Matrix** | `src/omniverse/megacorp/top1000.py` | 20 sectors x 50 companies (`#1`–`#1000`) Past/Present/Future | `test_top_1000_companies_complete_past_present_future_coverage` |
| **Governments, Rules & Markets** | `src/omniverse/megacorp/governments_markets.py` | 8 sovereign jurisdictions (`US`, `INDIA`, `EU`, `UK`, `SINGAPORE`, `UAE`, `JAPAN`, `SWITZERLAND`) + 6 market asset classes | `test_governments_rules_and_market_regimes_engine` |
| **Global Wealth Flywheels** | `src/omniverse/megacorp/wealth_and_investors.py` | 12 institutional archetypes + 50 monetization models; ROIC vs WACC EVA; strict Reconciled vs Pipeline ledger split | `test_global_wealth_and_monetization_engine` |
| **Shark Tank & VC/PE Panel** | `src/omniverse/megacorp/wealth_and_investors.py` | 8 evaluators (`Shark Tank`, `YC`, `Sequoia/a16z`, `PE`, `Sovereign Endowment`); royalty/liquidation trap detection + `SecurityGovernor` HMAC gate | `test_shark_tank_and_institutional_investor_panel` |
| **Cosmos-300 Sovereign Stack** | `src/omniverse/cosmos300/` | 6 Levels (`L1`–`L6`) x 30 Domains (`D01`–`D30`) = 300 executable systems (`900` files in `dist/cosmos_300_projects/`) | `tests/test_cosmos300_registry_and_kernels.py` |
| **112-Project Monorepo & Kernels** | `omni-titan-master-monorepo/`, `prometheus_universal_genesis.py`, `src/byox/` | `112` projects (`1,603` files), `32` Prometheus deep-tech engines, `10` BYOX zero-dependency engines | `deep_production_audit.py` + `apex_singularity_kernel.py` + `byox.benchmarks.runner` |

When loaded by **Google Antigravity (`agy`)**, **Claude Code**, **OpenAI Codex**, or **Cursor**, always consult `GLOSSARY.md` and `docs/adr/` first, treat every capital/external action > `$10,000 USD` as a **Gated Operation** inside `PendingActionsQueue`, and finish only when `python -m pytest` passes 100%.
