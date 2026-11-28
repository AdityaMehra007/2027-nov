# PRJ-03: Credit Risk Scoring, Logistic PD Model & NPA Reduction Policy

**Domain:** FinTech & Risk Management  
**Target Roles:** Credit Risk Analyst, Fintech Lending Ops, Banking Risk Associate, Decision Scientist  
**Target Companies:** Bajaj Finance, HDFC Bank, ICICI Bank, Razorpay, CRED, Paytm, JPMorgan Chase  
**Dataset:** `credit_loan_portfolio_2000.csv (2,000 Retail Loan Applications)`  

## Business Problem
A retail NBFC's Non-Performing Asset (NPA) ratio climbed toward ~15% in high-risk personal loan segments. Risk leadership needs data-driven underwriting cutoffs that slash expected credit losses without choking growth.

## Deliverable Files in This Folder
- [`credit_loan_portfolio_2000.csv`](./credit_loan_portfolio_2000.csv)
- [`03_Credit_Risk_Scorecard.xlsx`](./03_Credit_Risk_Scorecard.xlsx)
- [`03_credit_risk_queries.sql`](./03_credit_risk_queries.sql)
- [`03_Credit_Underwriting_Policy_Brief.pdf`](./03_Credit_Underwriting_Policy_Brief.pdf)
- [`README.md`](./README.md)

## Headline Verified Metrics
- 2,000 loan records modeled with Logistic Regression PD scoring (AUC >= 0.70)
- DTI > 0.42 & Tenure < 2 yrs cohorts drive ~3x-4x default multiplier
- Targeted cutoff cuts portfolio NPA significantly while rejecting < 15% of applications

## 30-Second Interview Elevator Pitch
> I analyzed 2,000 retail loans using SQL and a Logistic Regression Probability-of-Default model. Borrowers with DTI above 0.42 and under 2 years of tenure defaulted at over 3x the base rate; simulating a targeted underwriting rule cut portfolio NPA substantially while preserving >85% approval volume.

## 3-Minute Walkthrough
Step 1: Audited loan cohorts by income tier, DTI, credit score, and employment tenure via SQLite queries. Step 2: Trained an L2-regularized Logistic Regression model predicting PD and Expected Loss (EL = PD * LGD * EAD). Step 3: Constructed a 2x2 Risk vs. Ticket-Size Matrix and quantified NPA reduction vs. lost interest revenue trade-offs.

## Top 5 Interview Cross-Examination Q&As
1. **Define Expected Loss (EL) in banking.**  
   EL = PD (Probability of Default) x LGD (Loss Given Default, 1 - Recovery Rate) x EAD (Exposure at Default).
2. **Why not reject everyone with any risk?**  
   Lending optimizes risk-adjusted spread (Yield - Expected Loss - Cost of Funds), not zero defaults; overly tight rules kill profitable interest margin.
3. **What does ROC-AUC tell you for credit scoring?**  
   The probability that a randomly chosen defaulter receives a higher predicted risk score than a randomly chosen non-defaulter.
4. **Difference between Gross NPA and Net NPA?**  
   Gross NPA is total overdue principal (>90 DPD); Net NPA subtracts specific loss provisions already held by the lender.
5. **How would you prevent model drift after deploying new rules?**  
   Track Population Stability Index (PSI) monthly on application features and monitor vintage 30+/90+ DPD curves.
