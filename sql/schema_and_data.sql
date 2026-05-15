CREATE DATABASE IF NOT EXISTS sales_analysis;

USE sales_analysis;

CREATE TABLE IF NOT EXISTS customers(
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    city VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS products(
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    price FLOAT
);

CREATE TABLE IF NOT EXISTS sales(
    sale_id INT PRIMARY KEY,
    customer_id INT,
    product_id INT,
    quantity INT,
    sale_date DATE,
    region VARCHAR(50),
    FOREIGN KEY(customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY(product_id) REFERENCES products(product_id)
);

-- Insert Sample Data (IGNORE prevents duplicate key errors if run multiple times)
INSERT IGNORE INTO customers VALUES
(1,'Rahul','Delhi'),
(2,'Sneha','Mumbai'),
(3,'Arjun','Chennai');

INSERT IGNORE INTO products VALUES
(101,'Laptop','Electronics',50000),
(102,'Mobile','Electronics',20000),
(103,'Headphones','Accessories',2000);

INSERT IGNORE INTO sales VALUES
(1,1,101,2,'2025-01-10','North'),
(2,2,102,3,'2025-01-15','West'),
(3,3,103,5,'2025-02-01','South');
