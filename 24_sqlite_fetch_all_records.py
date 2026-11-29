"""
Question 24: Write a program to create table and fetch all records using fetchall() and display using loop.
"""

import sqlite3

con = sqlite3.connect("student.db")
cur = con.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS student(id INTEGER, name TEXT)")
cur.execute("DELETE FROM student")
cur.executemany("INSERT INTO student VALUES(?,?)", [
    (1, "Arun"),
    (2, "Anu"),
    (3, "Rahul")
])
con.commit()
cur.execute("SELECT * FROM student")
records = cur.fetchall()
for row in records:
    print(row)
con.close()
