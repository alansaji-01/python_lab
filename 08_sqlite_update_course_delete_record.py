"""
Question 8: Write a Python program to update the course of a student and delete a record from table using SQLite.
"""

import sqlite3

con = sqlite3.connect("college.db")
cur = con.cursor()
cur.execute("UPDATE student SET course=? WHERE id=?", ("MCA", 2))
cur.execute("DELETE FROM student WHERE id=?", (3,))
con.commit()
cur.execute("SELECT * FROM student")
for row in cur.fetchall():
    print(row)
con.close()
