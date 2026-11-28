# PRJ-02: Budget vs. Actual (BvA) Variance & Cost Governance Dashboard

**Domain:** Finance & Accounting (FP&A)  
**Target Roles:** FP&A Analyst, Business Finance Partner, Management Accountant, GCC Finance Associate  
**Target Companies:** Amazon, Flipkart, Swiggy, Wells Fargo, Genpact, Accenture, SAP  
**Dataset:** `SIMULATED_PORTFOLIO_DATASET: 12-Month x 5-Department SaaS Operating Budget & Actuals`  

## Business Problem
A growth-stage B2B SaaS firm overshot its Q3 operating budget by ~22%, compressing runway. The CFO needs price-vs-volume variance decomposition, department drill-downs, and governance controls.

## Deliverable Files in This Folder
- [`02_SaaS_BvA_Variance_Model.xlsx`](./02_SaaS_BvA_Variance_Model.xlsx)
- [`02_bva_queries.sql`](./02_bva_queries.sql)
- [`02_CFO_Variance_Commentary.pdf`](./02_CFO_Variance_Commentary.pdf)
- [`README.md`](./README.md)

## Headline Verified Metrics
- 68%+ of Q3 overrun isolated to Engineering Cloud Infrastructure volume variance
- Exact Price Variance vs Volume Variance decomposition across 5 cost centers
- Automated Red/Amber/Green variance threshold rules

## 30-Second Interview Elevator Pitch
> I engineered a SaaS Budget vs. Actual variance framework across 5 departments. Decomposing overruns into Price vs. Volume variance proved that 68%+ of the Q3 overspend came from unbudgeted cloud compute scaling (volume), not unit rate hikes, enabling targeted FinOps governance.

## 3-Minute Walkthrough
Step 1: Modeled monthly Budget vs. Actual spend across Engineering, Sales, Marketing, G&A, and CS. Step 2: Separated Volume Variance ((Actual Qty - Budget Qty) * Budget Price) from Rate Variance ((Actual Price - Budget Price) * Actual Qty). Step 3: Built RAG threshold alerts in Excel and SQL rollups, delivering a 1-page CFO action brief recommending reserved cloud instances and budget gates.

## Top 5 Interview Cross-Examination Q&As
1. **Difference between Price Variance and Volume Variance?**  
   Volume variance measures spend deviation from consuming more or fewer units at planned unit cost; Price/Rate variance measures deviation in cost per unit.
2. **Is an unfavorable Marketing spend variance always bad?**  
   No — if higher spend scales customer acquisition at healthy CAC Payback (<12 months) and LTV:CAC (>3x), revenue growth justifies controlled variance.
3. **What does a waterfall bridge show a CFO?**  
   It visually reconciles budgeted EBIT to actual EBIT step-by-step across revenue mix, COGS, and departmental opex drivers.
4. **How do you enforce cloud cost governance without slowing Engineering?**  
   Tag workloads by team, set 80%/100% automated spend alerts, and use 1-year reserved commitments for predictable baseline compute.
5. **What is a rolling forecast vs static annual budget?**  
   A static budget locks targets at year-start; a rolling forecast updates the next 4-6 quarters monthly/quarterly using latest run-rate reality.
