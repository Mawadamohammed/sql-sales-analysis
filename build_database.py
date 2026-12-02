"""Builds a small FAKE SQLite database (shop.db). All values are invented.

Run: python build_database.py     (fixed seed: same data every time)
"""
import random
import sqlite3
from datetime import date, timedelta
from pathlib import Path

random.seed(7)
Path("shop.db").unlink(missing_ok=True)
con = sqlite3.connect("shop.db")
con.executescript(Path("sql/schema.sql").read_text(encoding="utf-8"))

cities = ["Cairo", "Giza", "Alexandria", "Mansoura"]
products = [
    ("Mouse", "Accessories", 120), ("Keyboard", "Accessories", 480),
    ("Headset", "Accessories", 650), ("Monitor", "Displays", 2950),
    ("Laptop Bag", "Bags", 350), ("Webcam", "Accessories", 800),
]
con.executemany("INSERT INTO products(name, category, price) VALUES (?,?,?)", products)
for i in range(1, 41):
    con.execute("INSERT INTO customers(name, city) VALUES (?,?)", (f"Customer {i}", random.choice(cities)))

start = date(2026, 1, 1)
for _ in range(300):
    customer_id = random.randint(1, 40)
    day = start + timedelta(days=random.randint(0, 119))
    cur = con.execute("INSERT INTO orders(customer_id, order_date) VALUES (?,?)", (customer_id, day.isoformat()))
    for _ in range(random.randint(1, 3)):
        con.execute(
            "INSERT INTO order_items(order_id, product_id, quantity) VALUES (?,?,?)",
            (cur.lastrowid, random.randint(1, len(products)), random.randint(1, 4)),
        )
con.commit()
for table in ["customers", "products", "orders", "order_items"]:
    print(table, con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0], "rows")
con.close()
