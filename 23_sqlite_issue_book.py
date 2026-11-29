"""
Question 23: Create SQLite database with table. Implement issue book functionality (update available to No).
"""

import sqlite3

con = sqlite3.connect("library.db")
try:
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS book (
            id INTEGER,
            title TEXT NOT NULL,
            available TEXT NOT NULL
        )
    """)

    # Prepare one predictable sample book for this practical demonstration.
    cur.execute("DELETE FROM book")
    cur.execute(
        "INSERT INTO book (id, title, available) VALUES (?, ?, ?)",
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
