WITH rfm AS (SELECT customer_id, MIN(days_ago) AS recency_days, COUNT(*) AS frequency, ROUND(SUM(order_value_inr),2) AS monetary FROM ecommerce_txns GROUP BY customer_id) SELECT customer_id, recency_days, frequency, monetary FROM rfm ORDER BY monetary DESC LIMIT 25;

SELECT category, COUNT(*) AS orders, ROUND(SUM(order_value_inr),2) AS revenue_inr FROM ecommerce_txns GROUP BY category ORDER BY revenue_inr DESC;
