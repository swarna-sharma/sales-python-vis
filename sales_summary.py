import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to the database
conn = sqlite3.connect("sales_data.db")

# SQL query
query = """
SELECT 
    product, 
    SUM(quantity) AS total_qty, 
    SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
"""
df = pd.read_sql_query(query, conn)
conn.close()

# Print summary
print("\n--- Sales Summary ---")
print(df)

# Plot revenue
df.plot(kind='bar', x='product', y='revenue', legend=False, color='skyblue')
plt.title("Revenue by Product")
plt.ylabel("Revenue ($)")
plt.xlabel("Product")
plt.tight_layout()
plt.show()

total_revenue = df['revenue'].sum()
print("\nTotal Revenue:", total_revenue)

total_qty = df['total_qty'].sum()
print("Total Quantity Sold:", total_qty)

df.plot(kind='bar', x='product', y='revenue', color=['skyblue','orange','green','red','purple'])
