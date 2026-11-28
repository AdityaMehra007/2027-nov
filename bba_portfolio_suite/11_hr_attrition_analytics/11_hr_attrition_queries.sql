SELECT department, COUNT(*) AS headcount, SUM(attrited) AS exits, ROUND(AVG(attrited)*100,2) AS attrition_pct FROM hr_employees GROUP BY department ORDER BY attrition_pct DESC;

SELECT overtime, CASE WHEN compa_ratio < 0.85 THEN 'UNDERPAID' ELSE 'MARKET_ALIGNED' END AS pay_band, COUNT(*) AS employees, ROUND(AVG(attrited)*100,2) AS attrition_pct FROM hr_employees GROUP BY overtime, pay_band;
