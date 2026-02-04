-- Schema: customers and orders
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT PRIMARY KEY,
    region TEXT,
    signup_date DATE
);

CREATE TABLE IF NOT EXISTS orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE,
    amount NUMERIC,
    CONSTRAINT fk_customer FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

-- Target table for regional_sales_metrics (created/overwritten by write.py)
CREATE TABLE IF NOT EXISTS regional_sales_metrics (
    region TEXT,
    total_sales NUMERIC,
    order_count BIGINT,
    avg_order_amount NUMERIC
);

-- Sample data
INSERT INTO customers (customer_id, region, signup_date) VALUES
    (1, 'North', '2024-01-01'),
    (2, 'South', '2024-01-15'),
    (3, 'North', '2024-02-01'),
    (4, 'East', '2024-02-10'),
    (5, 'South', '2024-03-01')
ON CONFLICT (customer_id) DO NOTHING;

INSERT INTO orders (order_id, customer_id, order_date, amount) VALUES
    (1, 1, '2024-02-01', 100.50),
    (2, 2, '2024-02-02', 75.25),
    (3, 1, '2024-02-03', 200.00),
    (4, 3, '2024-02-04', 50.00),
    (5, 2, '2024-02-05', 125.75),
    (6, 4, '2024-02-06', 300.00),
    (7, 5, '2024-02-07', 85.50),
    (8, 1, '2024-02-08', 90.00)
ON CONFLICT (order_id) DO NOTHING;
