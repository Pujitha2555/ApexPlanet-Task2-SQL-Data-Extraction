# %%
import sqlite3

conn=sqlite3.connect("sales.db")
cursor=conn.cursor()

print("Database created successfully")
# %%
import pandas as pd
df=pd.read_csv("cleaned_sales.csv")
df.head()
# %%
cursor.execute("""CREATE TABLE IF NOT EXISTS sales(sale_id INTEGER,branch TEXT,city TEXT,customer_type TEXT,gender TEXT,product_name TEXT,product_category TEXT,unit_price REAL,quantity INTEGER,tax REAL,total_price REAL)""")

conn.commit()

print("Table created successfully")
# %%
for index, row in df.iterrows():
    cursor.execute("""INSERT INTO sales VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",(row['sale_id'],row['branch'],row['city'],row['customer_type'],row['gender'],row['product_name'],row['product_category'],row['unit_price'],row['quantity'],row['tax'],row['total_price']))

conn.commit()

print("Data inserted successfully")
# %%
cursor.execute("SELECT * FROM sales LIMIT 5")

rows=cursor.fetchall()

for row in rows:
    print(row)
# %%
cursor.execute("""SELECT city, COUNT(*) as total_sales
FROM sales
GROUP BY city""")

rows=cursor.fetchall()

for row in rows:
    print(row)
# %%
cursor.execute("""
SELECT city, SUM(total_price) as revenue
FROM sales
GROUP BY city
ORDER BY revenue DESC""")

rows=cursor.fetchall()

for row in rows:
    print(row)
# %%
cursor.execute("""
SELECT product_category, AVG(total_price) as avg_sales
FROM sales
GROUP BY product_category
ORDER BY avg_sales DESC""")

rows=cursor.fetchall()

for row in rows:
    print(row)
# %%
cursor.execute("""
SELECT customer_type, COUNT(*) as
total_customers
FROM sales
GROUP BY customer_type""")

rows=cursor.fetchall()

for row in rows:
    print(row)
# %%
cursor.execute("""
SELECT product_name, SUM(total_price) as revenue
FROM sales
GROUP BY product_name
ORDER BY revenue DESC
LIMIT 10""")

rows=cursor.fetchall()

for row in rows:
    print(row)
# %%
cursor.execute("""
SELECT city, AVG(total_price) as avg_sale
FROM sales
GROUP BY city
ORDER BY avg_sale DESC""")

rows=cursor.fetchall()

for row in rows:
    print(row)
# %%
cursor.execute("""
SELECT city, COUNT(*) as sales_count
FROM sales
GROUP BY city
HAVING COUNT(*) > 650""")

rows=cursor.fetchall()

for row in rows:
    print(row)
# %%
cursor.execute("""
SELECT * FROM sales
WHERE city='New York'
LIMIT 5
""")

for row in cursor.fetchall():
    print(row)
# %%
cursor.execute("""
SELECT
MIN(total_price) as min_sale,
MAX(total_price) as max_sale
FROM sales""")

for row in cursor.fetchall():
    print(row)
# %%
conn.close()

print("Database connection closed")