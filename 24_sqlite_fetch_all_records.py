"""
Question 24: Write a program to create table and fetch all records using fetchall() and display using loop.
"""

import sqlite3

con = sqlite3.connect("student.db")
try:
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER,
            name TEXT NOT NULL
        )
    """)

    cur.execute("DELETE FROM student")
    cur.executemany(
        "INSERT INTO student (id, name) VALUES (?, ?)",
        [(1, "Arun"), (2, "Anu"), (3, "Rahul")]
    )
    con.commit()

    cur.execute("SELECT * FROM student ORDER BY id")
    records = cur.fetchall()
    for row in records:
        print(row)
finally:
    con.close()
