import sqlite3

# Connect (creates file if not exists)
conn = sqlite3.connect("sales_data.db")
cur = conn.cursor()

# Create table
cur.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product TEXT,
    quantity INTEGER,
    price REAL
)
""")

# Insert sample rows
data = [
    ('Laptop', 5, 800),
    ('Phone', 10, 500),
    ('Tablet', 7, 300),
    ('Headphones', 12, 150),
    ('Charger', 15, 50)
]
cur.executemany("INSERT INTO sales (product, quantity, price) VALUES (?, ?, ?)", data)

conn.commit()
conn.close()

print("Database created with sample data!")
