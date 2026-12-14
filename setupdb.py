import sqlite3

con = sqlite3.connect("shop.db")
cursor = con.cursor()
cursor.execute("DROP TABLE IF EXISTS order_items")
cursor.execute("DROP TABLE IF EXISTS orders")
cursor.execute("DROP TABLE IF EXISTS cart")
cursor.execute("DROP TABLE IF EXISTS accounts")
cursor.execute("DROP TABLE IF EXISTS users")
cursor.execute("DROP TABLE IF EXISTS products")

cursor.execute("""CREATE TABLE products
                  (
                      id       INTEGER PRIMARY KEY AUTOINCREMENT,
                      name     VARCHAR(50)    NOT NULL,
                      price    DECIMAL(10, 2) NOT NULL,
                      quantity INTEGER        NOT NULL
                  )""")


cursor.execute(""" CREATE TABLE users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name VARCHAR(50) NOT NULL,
                    surname VARCHAR(30) NOT NULL,
                    email VARCHAR(50) NOT NULL
)""")

cursor.execute("""
CREATE TABLE accounts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        login VARCHAR(20) UNIQUE NOT NULL,
        password TEXT NOT NULL,
        user_id INTEGER NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users (id)
)

""")

cursor.execute("""
                CREATE TABLE cart(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                product_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (product_id) REFERENCES products(id)
                
                )

""")

cursor.execute("""CREATE TABLE orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        date TEXT NOT NULL,
        total DECIMAL(10, 2) NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users (id)
)""")


cursor.execute("""CREATE TABLE order_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        price DECIMAL(10, 2) NOT NULL,
        FOREIGN KEY (order_id) REFERENCES orders (id),
        FOREIGN KEY (product_id) REFERENCES products (id)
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
