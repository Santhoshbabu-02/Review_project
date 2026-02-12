import sqlite3

conn = sqlite3.connect("review_system.db")
cur = conn.cursor()

cur.execute("""
UPDATE orders
SET review_requested = 0,
    delivery_date = '2026-01-01',
    delivered = 1
""")

cur.execute("DELETE FROM review_tokens")

conn.commit()
conn.close()

print("All orders forced eligible ✅")
