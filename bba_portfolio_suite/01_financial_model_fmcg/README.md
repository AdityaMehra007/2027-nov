# PRJ-01: Integrated 3-Statement Financial Model & DCF Valuation (FMCG Case)

**Domain:** Finance & Accounting  
**Target Roles:** Financial Analyst, FP&A Associate, Investment Banking Analyst, Big 4 Advisory Analyst  
**Target Companies:** Goldman Sachs, JPMorgan Chase, Deloitte, EY, KPMG, PwC, Genpact, ITC  
**Dataset:** `SIMULATED_PORTFOLIO_DATASET: 3Y Historical + 5Y Forecast FMCG Financials (FY24-FY31)`  

## Business Problem
A listed Indian FMCG company has suffered ~300 bps EBITDA margin compression over 3 years while Cash Conversion Cycle ballooned from 45 to 72 days. Management needs a full 3-statement diagnostic, working capital audit, and intrinsic DCF valuation.

## Deliverable Files in This Folder
- [`01_FMCG_3Statement_DCF_Model.xlsx`](./01_FMCG_3Statement_DCF_Model.xlsx)
- [`01_Executive_Valuation_Memo.pdf`](./01_Executive_Valuation_Memo.pdf)
- [`README.md`](./README.md)

## Headline Verified Metrics
- Balance Sheet Check = 0.00 across all 8 years
- Cash Conversion Cycle expanded 45 -> 72 days (INR 340 Cr capital trapped)
- Base DCF vs Market Price valuation gap + 5x5 WACC x Terminal Growth grid

## 30-Second Interview Elevator Pitch
> I built a fully linked 3-statement model and DCF valuation for an Indian FMCG peer facing 300 bps margin pressure. With zero-error balance checks across 8 years, the model isolated INR 340 Cr trapped by a 45-to-72-day Cash Conversion Cycle expansion and benchmarked intrinsic equity value across Bull, Base, and Bear scenarios.

## 3-Minute Walkthrough
Step 1: Built segment revenue & COGS drivers in Assumptions_Drivers with a live scenario selector. Step 2: Linked Income Statement -> Balance Sheet -> Cash Flow Statement dynamically via Working Capital days (DSO/DIO/DPO) and Debt/PP&E schedules. Step 3: Computed WACC via CAPM (Risk-Free + Beta*ERP) and Unlevered FCF over 5 forecast years, cross-checked by Gordon Growth & Exit Multiple terminal values plus a 5x5 sensitivity grid.

## Top 5 Interview Cross-Examination Q&As
1. **Walk me through how all 3 financial statements link together.**  
   Net Income flows from the Income Statement to Retained Earnings on the Balance Sheet and starts the Cash Flow Statement. Non-cash D&A and Working Capital deltas adjust CFO; CapEx flows to CFI and PP&E; Debt/Dividends flow to CFF; Ending Cash links directly back to Cash on the Balance Sheet.
2. **What happens to all 3 statements if Depreciation increases by INR 10 Cr (tax rate 25%)?**  
   IS: EBIT drops 10 Cr, taxes drop 2.5 Cr, Net Income drops 7.5 Cr. CFS: Net Income -7.5 Cr + D&A +10 Cr = CFO up +2.5 Cr (tax shield). BS: Cash +2.5 Cr, Net PP&E -10 Cr -> Assets -7.5 Cr; Retained Earnings -7.5 Cr -> Balances.
3. **Why did Cash Conversion Cycle expansion trap cash?**  
   CCC = DIO + DSO - DPO. Rising inventory days (DIO) and slower customer collections (DSO) tie up operating cash before suppliers are paid.
4. **Why use Unlevered Free Cash Flow in DCF?**  
   UFCF represents cash available to all capital providers (debt + equity), matching Enterprise Value discounted at WACC before subtracting Net Debt.
5. **When is Exit Multiple preferable to Perpetuity Growth for Terminal Value?**  
   When cyclical peers trade on clear EV/EBITDA bands; Gordon Growth works best for mature, steady-state cash compounders where terminal growth stays below nominal GDP.
