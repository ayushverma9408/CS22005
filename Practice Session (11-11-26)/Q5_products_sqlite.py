# Q5. Products Table (SQLite)
# This script recreates its own practice table on every run.

import sqlite3
from pathlib import Path

DB_FILE = Path(__file__).with_name("products_practice.db")

products = [
    (1, "Pen", "Stationery", 10, 100),
    (2, "Notebook", "Stationery", 60, 50),
    (3, "Mouse", "Electronics", 450, 20),
    (4, "Keyboard", "Electronics", 900, 0),
    (5, "Bag", "Accessories", 700, 15),
    (6, "Bottle", "Accessories", 250, 40)
]

categories = ["Stationery", "Electronics", "Accessories"]


with sqlite3.connect(DB_FILE) as con:
    # Reset only this exercise's dedicated practice table for repeatable output.
    con.execute("DROP TABLE IF EXISTS products")

    con.execute("""
        CREATE TABLE products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            quantity INTEGER NOT NULL
        )
    """)

    con.executemany(
        "INSERT INTO products (id, name, category, price, quantity) VALUES (?, ?, ?, ?, ?)",
        products
    )

    def category_report(category):
        query = """
            SELECT COUNT(*), COALESCE(SUM(price * quantity), 0)
            FROM products
            WHERE category = ?
        """
        return con.execute(query, (category,)).fetchone()

    # (a) Update the Mouse price.
    con.execute(
        "UPDATE products SET price = ? WHERE name = ?",
        (480, "Mouse")
    )

    # (b) Delete products with no stock.
    con.execute("DELETE FROM products WHERE quantity = 0")

    # (c) Print product count and total stock value for each category.
    print("Category reports:")
    for category in categories:
        count, stock_value = category_report(category)
        print(f"{category}: {count} product(s), stock value = {stock_value:.2f}")

    # (d) Display the two most expensive products after the changes.
    print("\nTwo most expensive products:")
    rows = con.execute("""
        SELECT name, category, price, quantity
        FROM products
        ORDER BY price DESC, name ASC
        LIMIT 2
    """).fetchall()

    for name, category, price, quantity in rows:
        print(
            f"{name} | {category} | price = {price:.2f} | "
            f"quantity = {quantity}"
        )

con.close()
print("\nDatabase file:", DB_FILE.name)
