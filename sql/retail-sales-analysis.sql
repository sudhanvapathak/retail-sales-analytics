CREATE TABLE retail_sales (
    transaction_id      INTEGER PRIMARY KEY,
    date                DATE,
    customer_id         VARCHAR(50),
    gender              VARCHAR(20),
    age                 INTEGER,
    product_category    VARCHAR(100),
    quantity            INTEGER,
    price_per_unit      NUMERIC(10,2),
    total_amount        NUMERIC(12,2),
    year                INTEGER,
    month               INTEGER,
    day                 INTEGER,
    quarter             INTEGER,
    month_name          VARCHAR(20),
    day_of_week         VARCHAR(20),
    age_group           VARCHAR(10),
    price_range         VARCHAR(50),
    calculated_amount   NUMERIC(12,2)
);


ALTER TABLE retail_sales 
ADD COLUMN week_of_year INTEGER;

select * from retail_sales LIMIT 10;

-- Lets find out total sales by year
SELECT
    year,
    SUM(total_amount) AS total_sales,
    COUNT(DISTINCT customer_id) AS unique_customers,
    COUNT(*) AS total_transactions,
    AVG(total_amount) AS avg_transaction_value
FROM retail_sales
GROUP BY year
ORDER BY year DESC;

-- What are the top 5 categories?
SELECT
    product_category,
    SUM(total_amount) AS total_sales,
    COUNT(*) AS num_transactions,
    ROUND(100.0 * SUM(total_amount) / (SELECT SUM(total_amount) FROM retail_sales), 2) AS pct_of_total
FROM retail_sales
GROUP BY product_category
ORDER BY total_sales DESC
LIMIT 5;

-- What are sales by age group?

SELECT
    age_group,
    COUNT(DISTINCT customer_id) AS num_customers,
    SUM(total_amount) AS total_sales,
    AVG(total_amount) AS avg_transaction,
    ROUND(100.0 * SUM(total_amount) / (SELECT SUM(total_amount) FROM retail_sales), 2) AS pct_of_total
FROM retail_sales
WHERE age_group IS NOT NULL
GROUP BY age_group
ORDER BY total_sales DESC;

-- Who are the top 10 customers by spent lifetime?
SELECT
    customer_id,
    COUNT(*) AS num_purchases,
    SUM(total_amount) AS total_spent,
    AVG(total_amount) AS avg_purchase_value,
    MIN(date) AS first_purchase,
    MAX(date) AS last_purchase
FROM retail_sales
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10;

