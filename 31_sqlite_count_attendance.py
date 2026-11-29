"""
Question 31: Create an SQLite table, insert attendance records, and count present and absent students using an SQL query.
"""

import sqlite3

con = sqlite3.connect("attendance.db")
try:
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            status TEXT NOT NULL CHECK (status IN ('Present', 'Absent'))
        )
    """)
    cur.executemany(
        "INSERT OR REPLACE INTO attendance (id, name, status) VALUES (?, ?, ?)",
        [
            (1, "Arun", "Present"),
            (2, "Anu", "Absent"),
            (3, "Rahul", "Present"),
            (4, "Akhil", "Absent"),
            (5, "Ravi", "Present")
        ]
    )
    con.commit()

    cur.execute("SELECT status, COUNT(*) FROM attendance GROUP BY status ORDER BY status")
    for status, count in cur.fetchall():
        print(status, ":", count)
finally:
    con.close()
