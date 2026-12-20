
-- Technosignia Internship - Day 7
-- SQL Fundamentals
-- Database: day07_database.db

PRAGMA foreign_keys = ON;

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL,
    city TEXT,
    email TEXT
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT,
    price REAL
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    order_amount REAL,
    order_date TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

INSERT INTO customers VALUES
(1, 'Rahul', 'Pune', 'rahul@gmail.com'),
(2, 'Priya', 'Mumbai', 'priya@gmail.com'),
(3, 'Amit', 'Pune', 'amit@gmail.com'),
(4, 'Sneha', 'Thane', 'sneha@gmail.com'),
(5, 'Karan', 'Mumbai', 'karan@gmail.com'),
(6, 'Neha', 'Nashik', 'neha@gmail.com'),
(7, 'Rohit', 'Pune', 'rohit@gmail.com'),
(8, 'Pooja', 'Thane', 'pooja@gmail.com');

INSERT INTO products VALUES
(101, 'Laptop', 'Electronics', 55000),
(102, 'Mouse', 'Accessories', 500),
(103, 'Keyboard', 'Accessories', 1200),
(104, 'Monitor', 'Electronics', 15000),
(105, 'Headphones', 'Accessories', 2500),
(106, 'Mobile', 'Electronics', 20000);

INSERT INTO orders VALUES
(1001, 1, 101, 1, 55000, '2026-01-05'),
(1002, 2, 102, 2, 1000, '2026-01-06'),
(1003, 3, 104, 1, 15000, '2026-01-07'),
(1004, 1, 103, 2, 2400, '2026-01-08'),
(1005, 4, 105, 2, 5000, '2026-01-09'),
(1006, 5, 106, 1, 20000, '2026-01-10'),
(1007, 6, 102, 3, 1500, '2026-01-11'),
(1008, 7, 101, 1, 55000, '2026-01-12'),
(1009, 8, 104, 2, 30000, '2026-01-13'),
(1010, 2, 105, 1, 2500, '2026-01-14'),
(1011, 3, 106, 2, 40000, '2026-01-15'),
(1012, 4, 103, 3, 3600, '2026-01-16'),
(1013, 5, 102, 4, 2000, '2026-01-17'),
(1014, 1, 104, 1, 15000, '2026-01-18'),
(1015, 7, 105, 2, 5000, '2026-01-19');

-- QUERY 1
SELECT * FROM customers;

-- QUERY 2
SELECT * FROM customers WHERE city = 'Pune';

-- QUERY 3
SELECT * FROM customers WHERE city = 'Mumbai';

-- QUERY 4
SELECT * FROM orders WHERE order_amount > 5000;

-- QUERY 5
SELECT * FROM products ORDER BY price ASC;

-- QUERY 6
SELECT * FROM products ORDER BY price DESC;

-- QUERY 7
SELECT DISTINCT city FROM customers;

-- QUERY 8
SELECT COUNT(*) AS total_customers FROM customers;

-- QUERY 9
SELECT COUNT(*) AS total_products FROM products;

-- QUERY 10
SELECT SUM(order_amount) AS total_sales FROM orders;

-- QUERY 11
SELECT AVG(order_amount) AS average_order_value FROM orders;

-- QUERY 12
SELECT MAX(order_amount) AS maximum_order FROM orders;

-- QUERY 13
SELECT MIN(order_amount) AS minimum_order FROM orders;

-- QUERY 14
SELECT customer_id, SUM(order_amount) AS total_sales
FROM orders GROUP BY customer_id;

-- QUERY 15
SELECT product_id, SUM(order_amount) AS total_sales
FROM orders GROUP BY product_id;

-- QUERY 16
SELECT customer_id, SUM(order_amount) AS total_amount
FROM orders GROUP BY customer_id
HAVING SUM(order_amount) > 20000;

-- QUERY 17
SELECT DISTINCT category FROM products;

-- QUERY 18
SELECT * FROM products WHERE price > 10000;

-- QUERY 19
SELECT * FROM products ORDER BY price DESC LIMIT 3;

-- QUERY 20
SELECT products.product_name,
SUM(orders.quantity) AS total_quantity
FROM orders JOIN products
ON orders.product_id = products.product_id
GROUP BY products.product_id, products.product_name
ORDER BY total_quantity DESC;

-- QUERY 21
SELECT customers.customer_name, orders.order_id,
orders.order_amount
FROM customers JOIN orders
ON customers.customer_id = orders.customer_id;

-- QUERY 22
SELECT products.product_name, orders.quantity,
orders.order_amount
FROM products JOIN orders
ON products.product_id = orders.product_id;

-- QUERY 23
SELECT customers.city,
SUM(orders.order_amount) AS total_sales
FROM customers JOIN orders
ON customers.customer_id = orders.customer_id
GROUP BY customers.city;

-- QUERY 24
SELECT order_id, order_amount,
CASE
WHEN order_amount >= 20000 THEN 'High Value'
WHEN order_amount >= 5000 THEN 'Medium Value'
ELSE 'Low Value'
END AS order_category
FROM orders;

-- QUERY 25
SELECT customer_id, COUNT(*) AS total_orders
FROM orders GROUP BY customer_id
HAVING COUNT(*) > 1;
