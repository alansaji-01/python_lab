"""
Question 31: Create SQLite table. Insert records and count number of present and absent students using SQL query.
"""

import sqlite3

con = sqlite3.connect("attendance.db")
cur = con.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS attendance
(id INTEGER, name TEXT, status TEXT)""")
cur.execute("DELETE FROM attendance")
cur.executemany("INSERT INTO attendance VALUES(?,?,?)", [
    (1, "Arun", "Present"),
    (2, "Anu", "Absent"),
    (3, "Rahul", "Present"),
    (4, "Akhil", "Absent"),
    (5, "Ravi", "Present")
])
con.commit()
cur.execute("SELECT status, COUNT(*) FROM attendance GROUP BY status")
for row in cur.fetchall():
    print(row[0], ":", row[1])
con.close()
