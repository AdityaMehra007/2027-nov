# PRJ-04: RFM Customer Segmentation, CLV:CAC & Churn Retention Engine

**Domain:** Marketing & Consumer Analytics  
**Target Roles:** Growth Marketing Analyst, CRM Manager, Consumer Insights Analyst, Category Management Trainee  
**Target Companies:** Amazon, Flipkart, Nykaa, Swiggy, Zomato, Hindustan Unilever, Procter & Gamble  
**Dataset:** `ecommerce_transactions_5000.csv (5,000 Orders across 800 Customers)`  

## Business Problem
An e-commerce brand spends heavily on blanket customer acquisition without knowing which cohorts drive compounding Lifetime Value versus unprofitable one-and-done discount hunters.

## Deliverable Files in This Folder
- [`ecommerce_transactions_5000.csv`](./ecommerce_transactions_5000.csv)
- [`04_RFM_CLV_Optimization.xlsx`](./04_RFM_CLV_Optimization.xlsx)
- [`04_rfm_queries.sql`](./04_rfm_queries.sql)
- [`04_CMO_Retention_Deck.pptx`](./04_CMO_Retention_Deck.pptx)
- [`README.md`](./README.md)

## Headline Verified Metrics
- 5,000 transactions segmented into Champions, Loyal, Potential, At Risk, Hibernating & Lost
- Top Champions tier generates disproportionate share of net margin
- 30% acquisition-to-retention budget shift expands blended CLV:CAC ratio

## 30-Second Interview Elevator Pitch
> I segmented 5,000 e-commerce transactions across 800 customers via RFM quintile scoring and SQL cohorts. Finding that top Champions drove over a third of revenue while low-AOV discount buyers churned after order 1, I pitched an 8-slide CMO deck shifting 30% of broad ad spend into automated At-Risk retention triggers.

## 3-Minute Walkthrough
Step 1: Aggregated raw transaction logs in SQLite to compute Recency (days since last purchase), Frequency, and Monetary spend per customer. Step 2: Scored R, F, M on 1-5 quintiles and mapped 6 actionable segments with cohort CLV and CAC payback. Step 3: Built an 8-slide CMO presentation detailing 3 targeted retention campaigns (VIP early access, win-back bundles, subscription nudges).

## Top 5 Interview Cross-Examination Q&As
1. **Explain RFM and why Recency matters most.**  
   Recency measures freshness of engagement, Frequency measures habit, and Monetary measures spend capacity. Customers who bought recently have far higher response propensity than dormant whales.
2. **Formula for Customer Lifetime Value (CLV) and healthy CLV:CAC?**  
   Simple CLV = (AOV x Purchase Frequency x Gross Margin %) / Churn Rate (or x Avg Lifespan). Healthy SaaS/D2C targets CLV:CAC >= 3.0x with CAC payback <= 12 months.
3. **When can high CLV:CAC actually be a problem?**  
   If CLV:CAC is 10x+, the company may be under-investing in growth and ceding market share to faster rivals.
4. **How do you avoid vanity metrics in CRM retention?**  
   Measure incremental lift via randomized holdout control groups rather than raw email open rates.
5. **Difference between Cohort Retention and Aggregate Churn?**  
   Aggregate churn blends old loyal users with new signups, masking early onboarding drop-offs that Cohort Curves expose immediately.
