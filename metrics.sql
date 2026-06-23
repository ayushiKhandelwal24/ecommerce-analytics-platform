USE ecommerce_platform;

-- ==========================================
-- 3. GOLD LAYER: Business Insight Views
-- ==========================================

-- View 1: Daily Revenue Performance Breakdown
CREATE OR REPLACE VIEW gold_daily_revenue AS
SELECT 
    DATE(order_date) AS business_date,
    COUNT(order_id) AS total_orders,
    SUM(total_amount) AS total_gross_revenue,
    AVG(total_amount) AS average_order_value
FROM fct_orders
GROUP BY DATE(order_date)
ORDER BY business_date DESC;

-- View 2: High Value Categories Tracker
CREATE OR REPLACE VIEW gold_category_performance AS
SELECT 
    p.category,
    SUM(f.quantity) AS units_sold,
    SUM(f.total_amount) AS total_sales
FROM fct_orders f
JOIN dim_products p ON f.product_id = p.product_id
GROUP BY p.category;