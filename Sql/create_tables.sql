CREATE TABLE customers(
    customer_id INT PRIMARY KEY,
    region TEXT,
    signup_date DATE
);

CREATE TABLE orders(
    order_id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE,
    amount Numeric
)