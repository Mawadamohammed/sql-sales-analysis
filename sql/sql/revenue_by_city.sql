-- Revenue and average order value per city
SELECT c.city,
       COUNT(DISTINCT o.order_id)                                        AS orders,
       ROUND(SUM(oi.quantity * p.price), 2)                              AS revenue,
       ROUND(SUM(oi.quantity * p.price) / COUNT(DISTINCT o.order_id), 2) AS avg_order_value
FROM customers c
JOIN orders o       ON o.customer_id = c.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p     ON p.product_id = oi.product_id
GROUP BY c.city
ORDER BY revenue DESC;
