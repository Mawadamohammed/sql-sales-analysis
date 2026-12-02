-- Products ranked by revenue
SELECT p.name                                  AS product,
       p.category,
       SUM(oi.quantity)                        AS units_sold,
       ROUND(SUM(oi.quantity * p.price), 2)    AS revenue
FROM order_items oi
JOIN products p ON p.product_id = oi.product_id
GROUP BY p.product_id
ORDER BY revenue DESC;
