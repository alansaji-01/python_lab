"""
Question 24: Create an SQLite table, fetch all records using fetchall(), and display them using a loop.
"""

import sqlite3

con = sqlite3.connect("student.db")
try:
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        )
    """)
    cur.executemany(
        "INSERT OR IGNORE INTO student (id, name) VALUES (?, ?)",
        [
            (1, "Arun"),
            (2, "Anu"),
            (3, "Rahul")
        ]
    )
    con.commit()

    cur.execute("SELECT * FROM student ORDER BY id")
    records = cur.fetchall()
    for row in records:
        print(row)
finally:
    con.close()
