# Retail Sales Analytics Project ✨

**End-to-end retail analytics case study** using Python, PostgreSQL, and Tableau Public.

**Live Demo:** [Tableau Dashboard](https://public.tableau.com/app/profile/sudhanva.pathak/viz/retail-sales-dashboard/Story1?publish=yes)

---

## 🚀 Project Overview

Simulates a **Junior Data Analyst workflow** for retail sales analysis:


**Business Question:**  
*Which products, time periods, and customer segments drive the most revenue?*

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| **Python** (pandas, psycopg2) | Data cleaning & PostgreSQL import |
| **PostgreSQL** | Database storage & SQL analysis |
| **Tableau Public** | Interactive dashboard & visualizations |
| **Git/GitHub** | Version control & portfolio |

---

## 📊 Dataset & Features

**Raw data:** Retail transactions CSV (~1,000 rows)

**Key fields:**
transaction_id, date, customer_id, gender, age, product_category,
quantity, price_per_unit, total_amount

---

## 🔄 Complete Pipeline

### 1. **Python Data Cleaning** `python/clean_retail_data.py`

✅ Load raw CSV → pandas DataFrame
✅ Standardize column names (snake_case)
✅ Remove duplicates & invalid records
✅ Handle missing values:

Drop critical nulls (transaction_id, date, amounts)

Fill categories with "Unknown."

Fill age with median
✅ Fix data types (dates → datetime, text → numeric)
✅ Feature engineering (19 derived columns)
✅ Export cleaned CSV: retail_sales_clean.csv


### 2. **PostgreSQL Database** `sql/create_table.sql`

✅ Database: retail_analytics
✅ Table: retail_sales (19 columns, proper types)
✅ Import script: python/import_to_postgres.py

psycopg2 connection

Explicit row-by-row INSERT with column mapping


### 3. **SQL Analysis** `sql/analysis_queries.sql`

✅ Revenue by product category
✅ Monthly/quarterly sales trends
✅ Age group & gender performance
✅ Day-of-week patterns


### 4. **Tableau Dashboard** 

 4 interactive visualizations:

Sales by product category (bar)

Sales trend by month (line)

Revenue by age group (pie/bar)


💡 Key Insights (Examples)
From the Tableau dashboard analysis:

📈 Electronics & Beauty = top revenue categories
📅 May = peak sales Month 
👥 Age 50-60 = highest spending segment
