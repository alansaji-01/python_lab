"""
Question 7: Create SQLite database and table. Insert 3 records and display all.
"""

import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS student(id INTEGER, name TEXT, course TEXT)")
cur.executemany("INSERT INTO student VALUES(?,?,?)", [
    (1, "Arun", "MCA"),
    (2, "Anu", "BCA"),
    (3, "Rahul", "BSc")
])
con.commit()
cur.execute("SELECT * FROM student")
for row in cur.fetchall():
    print(row)
con.close()
