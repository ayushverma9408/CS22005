from pathlib import Path
import sqlite3
import tkinter as tk
from tkinter import messagebox

# Keep the database beside this Python file.
DB_FILE = Path(__file__).with_name("library.db")

con = sqlite3.connect(DB_FILE)
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS books (
    bid INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Available'
)
""")
con.commit()


def get_book_id():
    """Read and validate the Book ID entered in the first box."""
    try:
        bid = int(e1.get().strip())
        if bid <= 0:
            raise ValueError
        return bid
    except ValueError:
        messagebox.showerror("Invalid Book ID", "Enter a positive integer Book ID.")
        return None


def add_book():
    bid = get_book_id()
    if bid is None:
        return

    title = e2.get().strip()
    author = e3.get().strip()

    if not title or not author:
        messagebox.showerror("Missing details", "Enter both book title and author.")
        return

    try:
        cur.execute(
            "INSERT INTO books (bid, title, author) VALUES (?, ?, ?)",
            (bid, title, author)
        )
        con.commit()
        messagebox.showinfo("Success", "Book added successfully.")
        show_books()
    except sqlite3.IntegrityError:
        messagebox.showerror("Duplicate ID", "A book with this ID already exists.")


def issue_book():
    bid = get_book_id()
    if bid is None:
        return

    cur.execute(
        "UPDATE books SET status = 'Issued' "
        "WHERE bid = ? AND status = 'Available'",
        (bid,)
    )
    con.commit()

    if cur.rowcount:
        messagebox.showinfo("Success", "Book issued successfully.")
        show_books()
    else:
        messagebox.showinfo("Notice", "Book not found or it is already issued.")


def return_book():
    bid = get_book_id()
    if bid is None:
        return

    cur.execute(
        "UPDATE books SET status = 'Available' "
        "WHERE bid = ? AND status = 'Issued'",
        (bid,)
    )
    con.commit()

    if cur.rowcount:
        messagebox.showinfo("Success", "Book returned successfully.")
        show_books()
    else:
        messagebox.showinfo("Notice", "No issued book was found with this ID.")


def search_book():
    bid = get_book_id()
    if bid is None:
        return

    cur.execute("SELECT bid, title, author, status FROM books WHERE bid = ?", (bid,))
    book = cur.fetchone()

    if book:
        messagebox.showinfo(
            "Book Details",
            f"ID: {book[0]}\nTitle: {book[1]}\nAuthor: {book[2]}\nStatus: {book[3]}"
        )
    else:
        messagebox.showinfo("Search", "Book not found.")


def show_books():
    cur.execute("SELECT bid, title, author, status FROM books ORDER BY bid")
    books = cur.fetchall()

    output.delete("1.0", tk.END)
    if not books:
        output.insert(tk.END, "No books in the library yet.\n")
        return

    for book in books:
        output.insert(
            tk.END,
            f"ID: {book[0]} | Title: {book[1]} | "
            f"Author: {book[2]} | Status: {book[3]}\n"
        )


def close_app():
    """Close the database connection when the window is closed."""
    con.close()
    root.destroy()


root = tk.Tk()
root.title("Library Management System")
root.geometry("650x500")
root.protocol("WM_DELETE_WINDOW", close_app)

tk.Label(root, text="Library Management System",
         font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(root, text="Book ID").pack()
e1 = tk.Entry(root)
e1.pack()

tk.Label(root, text="Book Title").pack()
e2 = tk.Entry(root)
e2.pack()

tk.Label(root, text="Author").pack()
e3 = tk.Entry(root)
e3.pack()

tk.Button(root, text="Add Book", command=add_book).pack(pady=3)
tk.Button(root, text="Issue Book", command=issue_book).pack(pady=3)
tk.Button(root, text="Return Book", command=return_book).pack(pady=3)
tk.Button(root, text="Search Book", command=search_book).pack(pady=3)
tk.Button(root, text="Show All Books", command=show_books).pack(pady=3)

output = tk.Text(root, height=10, width=75)
output.pack(pady=10)

show_books()
root.mainloop()
