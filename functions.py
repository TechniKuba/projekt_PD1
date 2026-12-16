import sqlite3


def connect():
    con = sqlite3.connect("shop.db")
    con.execute(
        "PRAGMA foreign_keys = ON"
    )  # pilnowanie kluczy obcych aby np w koszyku nie dac prooduktu 999
    return con  # oddaje polaczenie reszcie programu


def add_user(con, name, surname, email):
    cursor = con.cursor()  # cursor wysyla polecenia SQL do bazy i odbiera wyniki
    cursor.execute(
        "INSERT INTO users (name,surname,email) VALUES (?,?,?)", [name, surname, email]
    )  # wstawia nowy wiersz kazdy ? zastepuje wartosc z listy obok
    con.commit()  # zapisuje zmiany w bazie na stale
    return (
        cursor.lastrowid
    )  # lastrowid daje numer id, który baza właśnie nadała nowo dodanemu wierszowi.


def add_account(con, login, password, user_id):
    cursor = con.cursor()
    cursor.execute(
        "INSERT INTO accounts (login, password, user_id) VALUES(?,?,?)",
        [login, password, user_id],
    )
    con.commit()


def add_products(con, name, quantity, price):
    cursor = con.cursor()
    cursor.execute(
        "INSERT INTO products (name, quantity, price) VALUES(?,?,?)",
        [name, quantity, price],
    )
    con.commit()


def add_to_cart(con, user_id, product_id, quantity):
    cursor = con.cursor()
    cursor.execute(
        "INSERT INTO cart ( user_id, product_id, quantity) VALUES(?,?,?)",
        [user_id, product_id, quantity],
    )
    con.commit()


def add_order(con, user_id, date, total):
    cursor = con.cursor()
    cursor.execute(
        "INSERT INTO orders (user_id, date,total) VALUES (?,?,?)",
        [user_id, date, total],
    )
    con.commit()
    return cursor.lastrowid  # id nowego zamowienia


def add_order_item(con, order_id, product_id, quantity, price):
    cursor = con.cursor()
    cursor.execute(
        "INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (?, ?, ?, ?)",
        [order_id, product_id, quantity, price],
    )
    con.commit()


def get_products(con):
    cursor = con.cursor()
    cursor.execute(
        "SELECT id, name, price, quantity FROM products"
    )  # pobiera wszystkie produkty
    return cursor.fetchall()  # lista wszystkich wierszy


def show_products(con):
    products = get_products(con)
    if len(products) == 0:
        print("Brak produktów")

    else:
        for product in products:
            product_id = product[
                0
            ]  # bierze pierwszy element wiersza liczymy od 0 kolejnosc jak w SELECT
            name = product[1]
            price = product[2]
            quantity = product[3]
            print(product_id, name, price, "zł", "dostępna ilość: ", quantity)


def get_product(con, product_id):
    cursor = con.cursor()
    cursor.execute(
        "SELECT name, price, quantity FROM products WHERE id = ?", [product_id]
    )
    return cursor.fetchone()  # zwraca jeden wiersz albo None jak nic nie znalazl


def get_cart_items(con, user_id):
    cursor = con.cursor()
    cursor.execute("SELECT product_id, quantity FROM cart WHERE user_id = ?", [user_id])
    return cursor.fetchall()


def put_in_cart(con, user_id):
    show_products(con)
    product_id = input("Numer produktu: ")
    quantity = input("Ile sztuk: ")

    if product_id.isdigit() == False or quantity.isdigit() == False:
        print("Wpisz liczby")
        return
    product_id = int(product_id)
    quantity = int(quantity)

    product = get_product(con, product_id)
    if product == None:
        print("Nie ma takiego produktu")
        return

    cart_items = get_cart_items(con, user_id)
    for cart_item in cart_items:
        if cart_item[0] == product_id:
            print("Ten produkt już jest w koszyku, usuń go i dodaj ponownie")
            return

    if quantity == 0 or quantity > product[2]:
        print("Zła ilość lub za mało w magazynie")
        return

    add_to_cart(con, user_id, product_id, quantity)
    print("Dodano do koszyka")


def show_cart(con, user_id):
    items = get_cart_items(con, user_id)
    if len(items) == 0:
        print("Koszyk jest pusty")
        return
    total = 0
    for item in items:
        product = get_product(con, item[0])
        name = product[0]
        price = product[1]
        cost = price * item[1]
        total = total + cost
        print(item[0], name, "x", item[1], "=", cost, "zł")
    print("Razem:", total, "zł")


def remove_from_cart(con, user_id):
    show_cart(con, user_id)
    product_id = input("Numer produktu do usunięcia: ")
    if product_id.isdigit() == False:
        print("Wpisz liczbę")
        return
    cursor = con.cursor()
    cursor.execute(
        "DELETE FROM cart WHERE user_id = ? AND product_id = ?",
        [user_id, int(product_id)],
    )
    con.commit()
    print("Usunięto z koszyka")


def login_exists(con, login):
    cursor = con.cursor()
    cursor.execute("SELECT id FROM accounts WHERE login = ?", [login])
    result = cursor.fetchone()
    if result == None:
        return False
    return True


def check_login(con, login, password):
    cursor = con.cursor()
    cursor.execute(
        "SELECT user_id FROM accounts WHERE login = ? AND password = ?",
        [login, password],
    )
    result = cursor.fetchone()
    if result == None:
        return None
    return result[0]


def get_user(con, user_id):
    cursor = con.cursor()
    cursor.execute("SELECT name, surname FROM users WHERE id = ?", [user_id])
    return cursor.fetchone()


def register(con):
    name = input("Imię: ")
    surname = input("Nazwisko: ")
    email = input("E-mail: ")
    login = input("Login: ")
    password = input("Hasło: ")

    if login_exists(con, login) == True:
        print("Taki login już istnieje")
        return

    user_id = add_user(con, name, surname, email)
    add_account(con, login, password, user_id)
    print("Zarejestrowano, możesz się zalogować")


def login_user(con):
    login = input("Login: ")
    password = input("Hasło: ")
    user_id = check_login(con, login, password)
    if user_id == None:
        print("Zły login lub hasło")
        return None
    return user_id


def update_quantity(con, product_id, new_quantity):
    cursor = con.cursor()  # cursor do polecen
    cursor.execute(
        "UPDATE products SET quantity = ? WHERE id = ?", [new_quantity, product_id]
    )  # UPDATE zmienia istniejacy wiersz: nowy stan magazynu
    con.commit()  # zapisuje zmiane


def clear_cart(con, user_id):
    cursor = con.cursor()
    cursor.execute(
        "DELETE FROM cart WHERE user_id = ?", [user_id]
    )  # usuwa caly koszyk tego usera
    con.commit()


def buy(con, user_id):
    items = get_cart_items(
        con, user_id
    )  # produkty z koszyka sprawdza czy jest co kupowac
    if len(items) == 0:
        print("Koszyk jest pusty")
        return
    total = 0  # suma zamowienia
    for item in items:  # sprawdzenie magazynu i liczenie sumy
        product = get_product(con, item[0])  # dostaje nazwe cene i stan magazynu
        if (
            item[1] > product[2]
        ):  # item 1 ile w magazynie a product 2 ile mamy w koszyku
            print("Za mało w magazynie:", product[0])
            return
        total = total + product[1] * item[1]  # total = 0

    order_id = add_order(
        con, user_id, "", total
    )  # tworzy zamowienie pusty tekst w kolumnie date,  dostaje id (lastrowid)
    for item in items:
        product = get_product(con, item[0])
        add_order_item(
            con, order_id, item[0], item[1], product[1]
        )  # pozycja zamowienia z kluczem obcym order_id
        new_quantity = (
            product[2] - item[1]
        )  # magazyn minus kupiona ilosc  2 bo pod 2 jest quantity
        update_quantity(con, item[0], new_quantity)  # zapisuje nowy stan magazynu
    clear_cart(con, user_id)  # po zakupie koszyk jest pusty
    print("Kupiono! Suma:", total, "zł")
