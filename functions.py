import sqlite3


def connect():
 con = sqlite3.connect("shop.db")
 con.execute("PRAGMA foreign_keys = ON") #pilnowanie kluczy obcych 
 return con


def add_user(con, name, surname, email):
    cursor = con.cursor()
    cursor.execute("INSERT INTO users (name,surname,email) VALUES (?,?,?)" ,[name,surname,email])
    con.commit()
    return cursor.lastrowid # id nowego usera

def add_account(con,login,password,user_id):
   cursor=con.cursor()
   cursor.execute("INSERT INTO accounts (login, password, user_id) VALUES(?,?,?)", [login, password, user_id])
   con.commit()


def add_products(con,name,quantity,price):
      cursor=con.cursor()
      cursor.execute("INSERT INTO products (name, quantity, price) VALUES(?,?,?)", [name,quantity,price])
      con.commit()

def add_to_cart(con,user_id,product_id,quantity):
   cursor=con.cursor()
   cursor.execute("INSERT INTO cart ( user_id, product_id, quantity) VALUES(?,?,?)", [user_id, product_id,quantity])
   con.commit()


def add_order(con,user_id, date,total):
   cursor=con.cursor()
   cursor.execute("INSERT INTO orders (user_id, date,total) VALUES (?,?,?)", [user_id, date,total])
   con.commit()
   return cursor.lastrowid # id nowego zamowienia

def add_order_item(con, order_id, product_id, quantity, price):
    cursor = con.cursor()
    cursor.execute("INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (?, ?, ?, ?)", [order_id, product_id, quantity, price])
    con.commit()