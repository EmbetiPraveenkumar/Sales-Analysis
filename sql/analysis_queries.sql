-- 1. Total Sales Revenue
SELECT 
SUM(products.price * sales.quantity) AS total_revenue
FROM sales
JOIN products
ON sales.product_id = products.product_id;

-- 2. Top Selling Products
SELECT 
products.product_name,
SUM(sales.quantity) AS total_quantity
FROM sales
JOIN products
ON sales.product_id = products.product_id
GROUP BY products.product_name
ORDER BY total_quantity DESC;

-- 3. Monthly Sales Report
SELECT 
MONTH(sale_date) AS month,
SUM(quantity) AS total_sales
FROM sales
GROUP BY month;

-- 4. Region-wise Revenue
SELECT 
region,
SUM(products.price * sales.quantity) AS revenue
FROM sales
JOIN products
ON sales.product_id = products.product_id
GROUP BY region;
