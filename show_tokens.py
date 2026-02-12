import sqlite3
import pandas as pd

conn = sqlite3.connect("review_system.db")

print(pd.read_sql("SELECT * FROM review_tokens", conn))
