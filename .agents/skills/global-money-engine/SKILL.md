---
name: global-money-engine
description: Operates the Global Money Engine (ADR-0009) from ₹1/day to ₹1,00,000/day across FY26-27 India tax/FX, 27-metric unit economics, 29 benchmarks, 10 deliverables, 24 n8n workflows, and V2B Antigravity Master Prompt packs.
---

# Global Money Engine (`ADR-0009` / `V2B`)

Use this skill whenever the user asks about scaling daily cashflow (`₹1/day -> ₹1,00,000/day`), unit economics, India FY 2026-27 tax/44ADA/GST rules, FX arbitrage (`1 USD ≈ ₹92.50`), global income benchmarks, or Global Money Engine automation workflows.

## Commands

```powershell
# Build all 10 deliverables, 24 n8n JSON workflows, 3 Antigravity sidecars, HTML cockpit & verify invariants
python -u -m omniverse.cli global-money --build-everything --export-prompt --verify

# View daily settled cash vs pipeline ledger
python -u -m omniverse.cli global-money --dashboard
```

## API & MCP Interfaces
- **HTTP JSON & Dashboard:** `/api/v1/money-engine/ladder`, `/api/v1/money-engine/benchmarks`, `/api/v1/money-engine/workflows`, `/api/v1/money-engine/dashboard`, `/money-engine`
- **MCP Tools:** `money_engine_ladder`, `money_engine_unit_economics`, `money_engine_benchmarks`, `money_engine_build_everything`, `money_engine_master_prompt`

## Invariants
- Strictly separate **Reconciled Collected Revenue** (settled cash) from **Pipeline Value** (quotes/projections).
- Route any live payment settlement or outbound campaign through `SecurityGovernor` / `PendingActionsQueue`.
