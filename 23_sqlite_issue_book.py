"""
Question 23: Create an SQLite database with a book table. Implement book issuing by updating available to 'No'.
"""

import sqlite3

con = sqlite3.connect("library.db")
try:
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS book (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            available TEXT NOT NULL
        )
    """)
    # Add the sample book only if it does not already exist.
    # Do not reset the availability when this program is run again.
    cur.execute(
        "INSERT OR IGNORE INTO book (id, title, available) VALUES (?, ?, ?)",
        (1, "Python", "Yes")
    )
    con.commit()

    try:
        book_id = int(input("Enter book ID: "))
    except ValueError:
        print("Please enter a valid book ID")
    else:
        cur.execute(
            "UPDATE book SET available = 'No' WHERE id = ? AND available = 'Yes'",
            (book_id,)
        )
        if cur.rowcount > 0:
            print("Book issued successfully")
        else:
            print("Book not available")

        con.commit()
finally:
    con.close()
