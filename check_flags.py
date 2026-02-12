import sqlite3
import pandas as pd

conn = sqlite3.connect("review_system.db")

print(pd.read_sql(
    "SELECT order_id, delivery_date, delivered, review_requested FROM orders",
    conn
))
