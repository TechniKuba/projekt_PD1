import sqlite3

con = sqlite3.connect("shop.db")
cursor = con.cursor()

cursor.execute("DROP TABLE IF EXISTS products")
cursor.execute("""CREATE TABLE products
                  (
                      id       INTEGER PRIMARY KEY AUTOINCREMENT,
                      name     VARCHAR(50)    NOT NULL,
                      price    DECIMAL(10, 2) NOT NULL,
                      quantity INTEGER        NOT NULL
                  )""")


cursor.execute(
    "INSERT INTO products (name, price,quantity) VALUES (?,?,?)",
    ["Logitech Superstrike X2 Mouse", 650, 20],
)
cursor.execute(
    "INSERT INTO products (name,price,quantity) VALUES (?,?,?)",
    ["Steelseries Nova Pro Wireless", 1200, 10],
)
cursor.execute(
    "INSERT INTO products (name,price,quantity) VALUES (?,?,?)",
    ['Samsung Odyssey G9 57"', 7600, 2],
)
cursor.execute(
    "INSERT INTO products (name,price, quantity) VALUES (?,?,?)", ["RTX 5090", 49500, 1]
)

con.commit()
