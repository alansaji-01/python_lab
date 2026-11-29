"""
Question 23: Create SQLite database with table. Implement issue book functionality (update available to No).
"""

import sqlite3

con = sqlite3.connect("library.db")
cur = con.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS book
(id INTEGER, title TEXT, available TEXT)""")
cur.execute("DELETE FROM book")
cur.execute("INSERT INTO book VALUES(1, 'Python', 'Yes')")
con.commit()
book_id = int(input("Enter book ID: "))
cur.execute(
    "UPDATE book SET available='No' WHERE id=? AND available='Yes'",
    (book_id,)
)
if cur.rowcount > 0:
    print("Book issued successfully")
else:
    print("Book not available")
con.commit()
con.close()
