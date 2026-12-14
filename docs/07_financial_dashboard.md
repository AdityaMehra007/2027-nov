# Deliverable 7: Centralized Financial Ledger & Cockpit

- **HTML Cockpit:** `E:/2027 nov/dist/global_money_engine/global_money_cockpit.html`
- **SQLite Ledger Tables:** `gm_ledger_entries` (settled vs pipeline flag, COGS, opex, tax reserve, owner draw, salary, investment income, personal expense, savings, customers/orders/leads) and `gm_balance_sheet`.

## Multi-Cadence Snapshot
| Cadence | Settled Rev | Pipeline | Gross Profit | Opex | Tax Reserve | Net Profit | Salary+Inv | Personal Exp | Owner Draw |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DAILY | ₹4,990 | ₹0 | ₹4,590 | ₹300 | ₹0 | ₹4,290 | ₹0 | ₹0 | ₹2,000 |
| WEEKLY | ₹4,990 | ₹0 | ₹4,590 | ₹300 | ₹0 | ₹4,290 | ₹0 | ₹0 | ₹2,000 |
| MONTHLY | ₹4,990 | ₹0 | ₹4,590 | ₹300 | ₹0 | ₹4,290 | ₹0 | ₹0 | ₹2,000 |
| ANNUAL | ₹4,990 | ₹0 | ₹4,590 | ₹300 | ₹0 | ₹4,290 | ₹0 | ₹0 | ₹2,000 |

- **Personal Net Worth:** ₹152,290.00 | **Paper Valuation (non-cash):** ₹12,870.00

## Accounting Formulas
- `gross_profit` = `reconciled_collected_revenue - direct_cogs`
- `operating_profit` = `gross_profit - operating_expenses`
- `net_profit` = `operating_profit - tax_reserved`
- `conversion_rate_pct` = `(orders_count / leads_count) * 100`
- `savings` = `max(0, (net_profit + salary + investment_income) - personal_expenses - debt_payments)`
- `retained_cash` = `max(0, net_profit - owner_draw)`
- `net_worth` = `liquid_cash_and_bank + investments - debt_liabilities`
