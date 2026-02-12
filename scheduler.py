import sqlite3
from datetime import datetime, timedelta
import secrets

DB = "review_system.db"

def generate_token():
    return secrets.token_urlsafe(16)

def run_scheduler():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    rows = cur.execute("""
        SELECT order_id, delivery_date, delivered, review_requested
        FROM orders
    """).fetchall()

    today = datetime.today().date()
    print("TODAY =", today)
    print("TOTAL ORDERS =", len(rows))

    for order_id, delivery_date, delivered, requested in rows:

        print("\nChecking:", order_id)
        print("delivery_date =", delivery_date)
        print("delivered =", delivered)
        print("review_requested =", requested)

        if not delivered:
            print("❌ not delivered — skip")
            continue

        if requested:
            print("❌ already requested — skip")
            continue

        delivery_date = datetime.strptime(delivery_date, "%Y-%m-%d").date()
        eligible_date = delivery_date + timedelta(days=2)

        print("eligible_date =", eligible_date)

        if today >= eligible_date:
            print("✅ ELIGIBLE — creating token")

            token = generate_token()

            cur.execute(
                "INSERT INTO review_tokens VALUES (?, ?, ?, ?)",
                (token, order_id, today, 0)
            )

            cur.execute(
                "UPDATE orders SET review_requested = 1 WHERE order_id = ?",
                (order_id,)
            )

            print("TOKEN:", token)

        else:
            print("❌ not yet eligible")

    conn.commit()
    conn.close()


if __name__ == "__main__":
    run_scheduler()
