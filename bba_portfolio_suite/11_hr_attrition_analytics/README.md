# PRJ-11: Enterprise IT Services Attrition Diagnostics & Retention ROI Model

**Domain:** HR & People Analytics  
**Target Roles:** People Analytics Specialist, HR Analyst, HRBP Management Trainee, Talent Operations Associate  
**Target Companies:** TCS, Infosys, Wipro, HCLTech, Accenture, Deloitte Human Capital, Darwinbox  
**Dataset:** `hr_employees_1500.csv (1,500 Employee Profiles & Exit Records)`  

## Business Problem
An IT services employer suffers ~24% voluntary attrition in mid-tenure engineering & analyst bands, burning hundreds of crores annually on hiring, bench idle time, and lost project ramp-up.

## Deliverable Files in This Folder
- [`hr_employees_1500.csv`](./hr_employees_1500.csv)
- [`11_HR_Attrition_Dashboard.xlsx`](./11_HR_Attrition_Dashboard.xlsx)
- [`11_hr_attrition_queries.sql`](./11_hr_attrition_queries.sql)
- [`11_CHRO_Retention_Strategy_Brief.pdf`](./11_CHRO_Retention_Strategy_Brief.pdf)
- [`README.md`](./README.md)

## Headline Verified Metrics
- 1,500 employee records analyzed across Tenure, Compa-Ratio, Overtime & Manager Rating
- Targeted retention ROI comparing program spend vs 1.5x replacement cost
- Manager Effectiveness & Promotion-Stagnation risk matrix

## 30-Second Interview Elevator Pitch
> I diagnosed voluntary attrition across 1,500 employee records using SQL and Excel risk matrices. Proving that chronic overtime combined with promotion stagnation (>3 years) and low manager ratings drove >2.5x exit rates, I built a CHRO ROI model showing targeted skill-linked retention yields over 3x return versus replacement costs.

## 3-Minute Walkthrough
Step 1: Loaded 1,500 HR records into SQLite and segmented attrition across department, tenure band, overtime flag, compa-ratio, and manager rating. Step 2: Identified the exact high-risk 'Flight Zone' (2-4 yr tenure + overtime + stagnant promo) and clustered exit interview root causes. Step 3: Quantified replacement cost (recruiting + onboarding + productivity ramp) against targeted intervention ROI.

## Top 5 Interview Cross-Examination Q&As
1. **Define Compa-Ratio and why it predicts flight risk.**  
   Compa-Ratio = Employee Salary / Market Midpoint for that grade. Falling below 0.85 while market demand is hot triggers poaching.
2. **Difference between Regrettable and Non-Regrettable attrition?**  
   Regrettable attrition loses top/high-potential performers; non-regrettable attrition exits chronic underperformers. Strategy focuses on slashing regrettable exits.
3. **Why shouldn't HR just give everyone a flat 15% raise?**  
   Flat raises waste budget on low-risk cohorts while failing to fix bad managers or career stagnation — the real drivers for top talent.
4. **What is a Stay Interview vs an Exit Interview?**  
   Exit interviews explain why someone already left; Stay Interviews proactively uncover friction for high performers before they start interviewing elsewhere.
5. **How do you quantify the hidden cost of employee turnover?**  
   Direct recruiting fees + HR/manager interview hours + signing bonuses + 3-6 months productivity ramp gap + client SLA risk.
