
-- ============================================================
-- DUKA ELECTRONICS: RETAIL SALES AND CUSTOMER ANALYTICS
-- SQL Analysis
-- Database: data/processed/duka_electronics.db
-- Tables: customers, products, transactions
-- SQL Engine: SQLite
-- ============================================================


-- QUERY 1: Overall business KPIs
-- Purpose: Calculate total revenue, orders, units sold
-- and average order value.

SELECT
    ROUND(SUM(revenue), 2) AS total_revenue,
    COUNT(DISTINCT transaction_id) AS total_orders,
    SUM(quantity) AS total_units_sold,
    ROUND(
        SUM(revenue) / COUNT(DISTINCT transaction_id), 2
    ) AS average_order_value
FROM transactions;


-- QUERY 2: Monthly revenue trends
-- Purpose: Identify revenue changes across months.

SELECT
    strftime('%Y-%m', order_date) AS sales_month,
    ROUND(SUM(revenue), 2) AS monthly_revenue,
    COUNT(DISTINCT transaction_id) AS total_orders
FROM transactions
GROUP BY strftime('%Y-%m', order_date)
ORDER BY sales_month;


-- QUERY 3: Product performance using JOIN
-- Purpose: Combine transactions and products to identify
-- the products generating the highest revenue.

SELECT
    p.product_name,
    p.category,
    SUM(t.quantity) AS units_sold,
    ROUND(SUM(t.revenue), 2) AS total_revenue
FROM transactions AS t
INNER JOIN products AS p
    ON t.product_id = p.product_id
GROUP BY p.product_id, p.product_name, p.category
ORDER BY total_revenue DESC;


-- QUERY 4: Branch performance
-- Purpose: Compare revenue and orders across branches.

SELECT
    branch,
    ROUND(SUM(revenue), 2) AS total_revenue,
    COUNT(DISTINCT transaction_id) AS total_orders,
    SUM(quantity) AS units_sold
FROM transactions
GROUP BY branch
ORDER BY total_revenue DESC;


-- QUERY 5: Customers with high total spending
-- Purpose: Use GROUP BY and HAVING to identify customers
-- whose total spending exceeds KES 50,000.

SELECT
    c.customer_id,
    c.county,
    COUNT(DISTINCT t.transaction_id) AS purchase_count,
    ROUND(SUM(t.revenue), 2) AS total_spending
FROM customers AS c
INNER JOIN transactions AS t
    ON c.customer_id = t.customer_id
GROUP BY c.customer_id, c.county
HAVING SUM(t.revenue) > 50000
ORDER BY total_spending DESC;


-- QUERY 6: Rank products by revenue using a window function
-- Purpose: Rank products from highest to lowest revenue.

WITH product_revenue AS (
    SELECT
        p.product_name,
        SUM(t.revenue) AS total_revenue
    FROM transactions AS t
    INNER JOIN products AS p
        ON t.product_id = p.product_id
    GROUP BY p.product_id, p.product_name
)
SELECT
    product_name,
    ROUND(total_revenue, 2) AS total_revenue,
    RANK() OVER (
        ORDER BY total_revenue DESC
    ) AS revenue_rank
FROM product_revenue
ORDER BY revenue_rank;


-- QUERY 7: Monthly revenue comparison using LAG
-- Purpose: Compare each month's revenue with the previous
-- month's revenue.

WITH monthly_sales AS (
    SELECT
        strftime('%Y-%m', order_date) AS sales_month,
        SUM(revenue) AS monthly_revenue
    FROM transactions
    GROUP BY strftime('%Y-%m', order_date)
),
monthly_comparison AS (
    SELECT
        sales_month,
        monthly_revenue,
        LAG(monthly_revenue) OVER (
            ORDER BY sales_month
        ) AS previous_month_revenue
    FROM monthly_sales
)
SELECT
    sales_month,
    ROUND(monthly_revenue, 2) AS monthly_revenue,
    ROUND(previous_month_revenue, 2) AS previous_month_revenue,
    ROUND(
        monthly_revenue - previous_month_revenue, 2
    ) AS revenue_change
FROM monthly_comparison
ORDER BY sales_month;


-- QUERY 8: Customer revenue by county
-- Purpose: Understand customer contribution across counties.

SELECT
    c.county,
    COUNT(DISTINCT c.customer_id) AS customer_count,
    ROUND(SUM(t.revenue), 2) AS total_revenue,
    ROUND(AVG(t.revenue), 2) AS average_transaction_revenue
FROM customers AS c
INNER JOIN transactions AS t
    ON c.customer_id = t.customer_id
GROUP BY c.county
ORDER BY total_revenue DESC;


-- END OF SQL ANALYSIS
