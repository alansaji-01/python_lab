"""
Question 16: Write a Python program to search a product by name from SQLite database and handle exception if product not found.
"""

import sqlite3

con = sqlite3.connect("shop.db")
cur = con.cursor()
try:
    name = input("Enter product name: ")
    cur.execute("SELECT * FROM product WHERE name=?", (name,))
    result = cur.fetchone()
    if result:
        print("Product Found:", result)
    else:
        raise Exception("Product not found")
except Exception as e:
    print(e)
finally:
    con.close()
