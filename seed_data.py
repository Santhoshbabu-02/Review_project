import sqlite3

conn = sqlite3.connect("review_system.db")
cur = conn.cursor()

# Insert products
products = [
("P001","Wireless Headphones","Electronics",1999),
("P002","Gaming Mouse","Electronics",799),
("P003","Mechanical Keyboard","Electronics",3499),
("P004","Smart Watch","Wearable",4999),
("P005","Bluetooth Speaker","Electronics",2499),
("P006","Laptop Backpack","Accessories",1299),
("P007","USB-C Charger","Electronics",599),
("P008","Fitness Band","Wearable",2199),
("P009","Webcam HD","Electronics",1599),
("P010","Portable SSD","Storage",6999)
]

cur.executemany("INSERT INTO products VALUES (?,?,?,?)", products)

# Insert orders
orders = [
("ORD001","Amit Sharma","amit@gmail.com","9000000001","P001","2026-02-01","2026-02-05",1,0),
("ORD002","Neha Patel","neha@gmail.com","9000000002","P002","2026-02-02","2026-02-06",1,0),
("ORD003","Rahul Verma","rahul@gmail.com","9000000003","P003","2026-02-03","2026-02-07",1,0),
("ORD004","Sneha Iyer","sneha@gmail.com","9000000004","P004","2026-02-04","2026-02-08",1,0),
("ORD005","Arjun Singh","arjun@gmail.com","9000000005","P005","2026-02-05","2026-02-09",1,0),
("ORD006","Priya Das","priya@gmail.com","9000000006","P006","2026-02-03","2026-02-06",1,0),
("ORD007","Karan Mehta","karan@gmail.com","9000000007","P007","2026-02-02","2026-02-05",1,0),
("ORD008","Meera Nair","meera@gmail.com","9000000008","P008","2026-02-01","2026-02-04",1,0),
("ORD009","Rohit Gupta","rohit@gmail.com","9000000009","P009","2026-02-06","2026-02-09",1,0),
("ORD010","Ananya Roy","ananya@gmail.com","9000000010","P010","2026-02-07","2026-02-10",1,0)
]

cur.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?,?,?,?)", orders)

conn.commit()
conn.close()

print("Sample data inserted ✅")
