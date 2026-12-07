-- Write your query below
SELECT seller.seller_name
FROM seller
WHERE seller.seller_id NOT IN (
SELECT 
seller.seller_id
FROM seller
INNER JOIN orders ON (orders.seller_id=seller.seller_id)
WHERE EXTRACT(YEAR FROM orders.sale_date) = 2020
)
ORDER BY seller.seller_name ASC