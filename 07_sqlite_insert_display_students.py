"""
Question 7: Create SQLite database and table. Insert 3 records and display all.
"""

import sqlite3

con = sqlite3.connect("college.db")
try:
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)
    cur.executemany(
        "INSERT OR REPLACE INTO student (id, name, course) VALUES (?, ?, ?)",
        [
            (1, "Arun", "MCA"),
            (2, "Anu", "BCA"),
            (3, "Rahul", "BSc")
        ]
    )
    con.commit()

    cur.execute("SELECT * FROM student ORDER BY id")
    for row in cur.fetchall():
        print(row)
finally:
    con.close()
