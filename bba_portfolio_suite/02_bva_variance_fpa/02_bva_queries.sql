SELECT quarter, department, ROUND(SUM(budget_inr),2) AS budget, ROUND(SUM(actual_inr),2) AS actual, ROUND(SUM(volume_variance_inr),2) AS vol_var, ROUND(SUM(price_variance_inr),2) AS price_var FROM bva_ledger GROUP BY quarter, department ORDER BY SUM(total_variance_inr) DESC;

SELECT department, COUNT(*) AS red_months FROM bva_ledger WHERE rag_status = 'RED' GROUP BY department;
