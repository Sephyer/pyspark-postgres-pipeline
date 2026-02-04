-- Analytics queries for regional_sales_metrics (output of the pipeline)

-- Top regions by total sales
SELECT region, total_sales, order_count, avg_order_amount
FROM regional_sales_metrics
ORDER BY total_sales DESC;

-- Regions with above-average order amounts
SELECT region, total_sales, order_count, avg_order_amount
FROM regional_sales_metrics
WHERE avg_order_amount > (SELECT AVG(avg_order_amount) FROM regional_sales_metrics);

-- Summary totals across all regions
SELECT
    SUM(total_sales) AS grand_total_sales,
    SUM(order_count) AS total_orders,
    AVG(avg_order_amount) AS overall_avg_order
FROM regional_sales_metrics;
