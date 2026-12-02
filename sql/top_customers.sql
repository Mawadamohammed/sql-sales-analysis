-- 5 customers who spent the most
SELECT c.name,
       c.city,
       COUNT(DISTINCT o.order_id)              AS orders,
       ROUND(SUM(oi.quantity * p.price), 2)    AS total_spent
FROM customers c
JOIN orders o       ON o.customer_id = c.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p     ON p.product_id = oi.product_id
GROUP BY c.customer_id
ORDER BY total_spent DESC
LIMIT 5;
