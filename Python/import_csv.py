import psycopg2
import pandas as pd

conn = psycopg2.connect(
    host="localhost",
    database="retail_analytics",
    user="postgres",
    password="1234"  # your password
)

csv_file = "retail_sales_clean.csv"
df = pd.read_csv(csv_file)

cursor = conn.cursor()

# Explicit column mapping (CSV column -> table column)
columns_sql = """
    transaction_id, date, customer_id, gender, age, product_category, 
    quantity, price_per_unit, total_amount, year, month, day, 
    quarter, month_name, day_of_week, week_of_year, age_group, 
    price_range, calculated_amount
"""

for index, row in df.iterrows():
    # Map each CSV column to exact table position
    cursor.execute(f"""
        INSERT INTO retail_sales ({columns_sql})
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        row['transaction_id'], row['date'], row['customer_id'], row['gender'], 
        row['age'], row['product_category'], row['quantity'], row['price_per_unit'], 
        row['total_amount'], row['year'], row['month'], row['day'], row['quarter'], 
        row['month_name'], row['day_of_week'], row['week_of_year'], row['age_group'], 
        row['price_range'], row['calculated_amount']
    ))

conn.commit()
print(f"✓ Imported {len(df)} rows with explicit column mapping!")
cursor.close()
conn.close()
