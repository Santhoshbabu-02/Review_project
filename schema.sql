CREATE TABLE products (
    product_id TEXT PRIMARY KEY,
    product_name TEXT,
    category TEXT,
    price REAL
);

CREATE TABLE orders (
    order_id TEXT PRIMARY KEY,
    customer_name TEXT,
    email TEXT,
    phone TEXT,
    product_id TEXT,
    order_date DATE,
    delivery_date DATE,
    delivered INTEGER,
    review_requested INTEGER
);

CREATE TABLE review_tokens (
    token TEXT PRIMARY KEY,
    order_id TEXT,
    created_at DATE,
    used INTEGER
);

CREATE TABLE reviews (
    review_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id TEXT,
    product_id TEXT,
    rating INTEGER,
    review_text TEXT,
    submitted_at DATE,
    ml_prediction TEXT,
    confidence REAL
);
