"""
Question 32: Write a Python program to establish SQLite connection, create table, insert monthly expenses and display total expense using SUM() query.
"""

import sqlite3

con = sqlite3.connect("expenses.db")
try:
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            month TEXT,
            amount REAL NOT NULL
        )
    """)

    cur.execute("DELETE FROM expenses")
    cur.executemany(
        "INSERT INTO expenses (month, amount) VALUES (?, ?)",
        [
            ("January", 5000),
            ("February", 6000),
            ("March", 4000)
        ]
    )
    con.commit()

    cur.execute("SELECT SUM(amount) FROM expenses")
    total = cur.fetchone()[0]
    print("Total Expense:", total)
finally:
    con.close()
