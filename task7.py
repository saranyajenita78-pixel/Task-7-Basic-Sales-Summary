import sqlite3
import matplotlib.pyplot as plt

# Connect to SQLite database
conn = sqlite3.connect("sales_data.db")
cursor = conn.cursor()

# Create sales table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    product TEXT,
    quantity INTEGER,
    price REAL
)
""")

# Remove old data
cursor.execute("DELETE FROM sales")

# Insert sample data
sales_data = [
    ("Laptop", 5, 50000),
    ("Mouse", 20, 500),
    ("Keyboard", 15, 1000),
    ("Monitor", 8, 12000)
]

cursor.executemany("INSERT INTO sales VALUES (?, ?, ?)", sales_data)
conn.commit()

# Query total quantity and revenue
cursor.execute("""
SELECT product,
       SUM(quantity) AS total_quantity,
       SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
""")

results = cursor.fetchall()

print("Sales Summary")
print("-" * 40)

products = []
revenues = []

for product, quantity, revenue in results:
    print(f"Product: {product}")
    print(f"Quantity Sold: {quantity}")
    print(f"Revenue: ₹{revenue}")
    print("-" * 40)

    products.append(product)
    revenues.append(revenue)

# Create bar chart
plt.figure(figsize=(8, 5))
plt.bar(products, revenues)
plt.title("Sales Revenue by Product")
plt.xlabel("Products")
plt.ylabel("Revenue (₹)")
plt.tight_layout()

# Save chart
plt.savefig("sales_chart.png")

# Show chart
plt.show()

# Close database
conn.close()
