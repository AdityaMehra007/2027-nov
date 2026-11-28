# PRJ-10: Mid-Market Manufacturing ERP Transformation Business Case & BRD

**Domain:** Business Analysis & Tech Consulting  
**Target Roles:** Business Analyst, Technology Consulting Analyst, ERP Functional Consultant, Transformation Associate  
**Target Companies:** Deloitte, Accenture, TCS, Infosys, Wipro, Cognizant, Capgemini, SAP  
**Dataset:** `SIMULATED_PORTFOLIO_DATASET: 5-Year ERP TCO, Labor Savings & 4-Vendor Weighted Scorecard`  

## Business Problem
A growing manufacturer still runs Order-to-Cash, Procure-to-Pay, and month-end close across disconnected Excel sheets, causing 14-day financial closes, frequent GST mismatches, and high order error rates.

## Deliverable Files in This Folder
- [`10_ERP_ROI_Vendor_Matrix.xlsx`](./10_ERP_ROI_Vendor_Matrix.xlsx)
- [`10_ERP_Transformation_BRD.pdf`](./10_ERP_Transformation_BRD.pdf)
- [`README.md`](./README.md)

## Headline Verified Metrics
- 20 structured Functional, Non-Functional & Integration requirements (REQ-001..REQ-020)
- 4-vendor weighted scoring: Zoho ERP / NetSuite / SAP Business One / Tally Prime
- 5-Year NPV, Payback Period & IRR model quantifying Month-End Close drop (14 -> 4 days)

## 30-Second Interview Elevator Pitch
> I built a complete Big 4 style ERP Transformation Business Case and 20-requirement BRD for a mid-market manufacturer. Mapping As-Is vs. To-Be O2C/P2P workflows and modeling 5-year TCO across 4 ERP vendors demonstrated a sub-2-year payback and 70% faster monthly close.

## 3-Minute Walkthrough
Step 1: Mapped As-Is vs. To-Be workflows for Order-to-Cash, Procure-to-Pay, and Financial Close, pinning exact delay hours and error rework. Step 2: Authored a formal Business Requirements Document covering Functional, NFR (uptime/RBAC), and GST/Bank API Integrations. Step 3: Built a weighted Vendor Scorecard and 5-year discounted cash flow ROI model plus a role-based Change Management training rollout.

## Top 5 Interview Cross-Examination Q&As
1. **What distinguishes a BRD from an SRS/FRD?**  
   A BRD captures 'what' the business needs and why (objectives, KPIs, high-level scope); an SRS/FRD defines technical system behavior and APIs for engineers.
2. **Why do 50%+ of ERP implementations fail?**  
   Poor change management, over-customizing core software to mimic broken legacy habits, and dirty master data migration.
3. **How do you calculate NPV vs Payback Period for IT investments?**  
   Payback counts years until cumulative net savings cover upfront CapEx; NPV discounts all 5-year cash flows at corporate WACC to capture time value of money.
4. **What non-functional requirements matter most for finance ERPs?**  
   Immutable audit trails, maker-checker RBAC segregation of duties, 99.9% uptime, and automated encrypted backups.
5. **How would you handle shop-floor resistance to the new ERP?**  
   Recruit departmental super-users early, run parallel sandbox UAT, tie training to daily role pain points, and phase go-live by module.
