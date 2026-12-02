-- Revenue and number of orders per month
SELECT substr(o.order_date, 1, 7)              AS month,
       COUNT(DISTINCT o.order_id)              AS orders,
       ROUND(SUM(oi.quantity * p.price), 2)    AS revenue
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p     ON p.product_id = oi.product_id
GROUP BY month
ORDER BY month;
