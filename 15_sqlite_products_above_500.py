"""
Question 15: Create an SQLite table, insert 5 products and display products whose price is greater than 500.
"""

import sqlite3

con = sqlite3.connect("shop.db")
try:
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS product (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)
    cur.executemany(
        "INSERT OR REPLACE INTO product (id, name, price) VALUES (?, ?, ?)",
        [
            (1, "Pen", 20),
            (2, "Bag", 800),
            (3, "Book", 100),
            (4, "Watch", 1500),
            (5, "Shoes", 900)
        ]
    )
    con.commit()

    cur.execute("SELECT * FROM product WHERE price > ? ORDER BY id", (500,))
    for row in cur.fetchall():
        print(row)
finally:
    con.close()
