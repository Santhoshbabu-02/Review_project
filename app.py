from fastapi import FastAPI, Form
import sqlite3
from datetime import datetime

app = FastAPI()

DB = "review_system.db"


def get_conn():
    return sqlite3.connect(DB)


@app.get("/")
def home():
    return {"status": "Review API running"}


@app.get("/review/{token}")
def open_review(token: str):
    conn = get_conn()
    cur = conn.cursor()

    row = cur.execute(
        "SELECT order_id, used FROM review_tokens WHERE token=?",
        (token,)
    ).fetchone()

    conn.close()

    if not row:
        return {"error": "Invalid token"}

    if row[1] == 1:
        return {"error": "Token already used"}

    return {
        "message": "Valid token",
        "order_id": row[0],
        "submit_url": "/submit_review"
    }


@app.post("/submit_review")
def submit_review(
    token: str = Form(...),
    rating: int = Form(...),
    review_text: str = Form(...)
):
    conn = get_conn()
    cur = conn.cursor()

    row = cur.execute(
        "SELECT order_id, used FROM review_tokens WHERE token=?",
        (token,)
    ).fetchone()

    if not row:
        conn.close()
        return {"error": "Invalid token"}

    if row[1] == 1:
        conn.close()
        return {"error": "Token already used"}

    order_id = row[0]

    # simple ML placeholder
    label = "fake" if "buy now" in review_text.lower() else "genuine"
    confidence = 0.88

    cur.execute("""
        INSERT INTO reviews
        (order_id, rating, review_text, ml_prediction, confidence, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        order_id,
        rating,
        review_text,
        label,
        confidence,
        datetime.now()
    ))

    cur.execute(
        "UPDATE review_tokens SET used=1 WHERE token=?",
        (token,)
    )

    conn.commit()
    conn.close()

    return {
        "status": "Review submitted",
        "ml_prediction": label
    }
