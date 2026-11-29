"""
Question 16: Search for a product by name in an SQLite database and handle the case where the product is not found.
"""

import sqlite3

con = sqlite3.connect("shop.db")
try:
    cur = con.cursor()
    name = input("Enter product name: ").strip()

    cur.execute("SELECT * FROM product WHERE name = ? COLLATE NOCASE", (name,))
    result = cur.fetchone()

    if result is None:
        raise LookupError("Product not found")

    print("Product Found:", result)
except LookupError as e:
    print(e)
finally:
    con.close()
