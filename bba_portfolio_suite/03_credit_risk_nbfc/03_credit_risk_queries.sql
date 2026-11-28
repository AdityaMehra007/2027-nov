SELECT risk_tier, COUNT(*) AS loans, ROUND(AVG(defaulted)*100,2) AS npa_pct, ROUND(SUM(expected_loss_lakh),2) AS total_el_lakh FROM credit_loans GROUP BY risk_tier ORDER BY npa_pct DESC;

SELECT CASE WHEN dti_ratio > 0.42 AND emp_years < 2.0 THEN 'TARGET_CUT_COHORT' ELSE 'CORE_POLICY_BOOK' END AS cohort, COUNT(*) AS applications, ROUND(AVG(defaulted)*100,2) AS default_rate_pct FROM credit_loans GROUP BY cohort;
