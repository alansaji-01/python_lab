"""
Question 7: Create SQLite database and table. Insert 3 records and display all.
"""

import sqlite3

con = sqlite3.connect("college.db")
try:
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER,
            name TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)

    # Reset sample rows so repeated runs always display exactly 3 records.
    cur.execute("DELETE FROM student")
    cur.executemany(
        "INSERT INTO student (id, name, course) VALUES (?, ?, ?)",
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
