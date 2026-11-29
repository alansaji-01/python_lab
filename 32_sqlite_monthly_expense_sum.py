"""
Question 32: Establish an SQLite connection, create a table, insert monthly expenses, and display the total using the SUM() query.
"""

import sqlite3

con = sqlite3.connect("expenses.db")
try:
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            month TEXT PRIMARY KEY,
            amount REAL NOT NULL CHECK (amount >= 0)
        )
    """)
    cur.executemany(
        "INSERT OR REPLACE INTO expenses (month, amount) VALUES (?, ?)",
        [
            ("January", 5000),
            ("February", 6000),
            ("March", 4000)
        ]
    )
    con.commit()

    cur.execute("SELECT SUM(amount) FROM expenses")
    total = cur.fetchone()[0] or 0
    print("Total Expense:", total)
finally:
    con.close()
