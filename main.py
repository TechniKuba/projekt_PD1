from functions import *

con = connect()  # laczy z baza shop.db

is_finished = False
while is_finished == False:
    print("\n" + "-" * 30)  # glowne menu dziala dopoki nie wybierzesz wyjscia
    print("\n--- SKLEP ---")
    print("1. Zaloguj się")
    print("2. Rejestracja")
    print("3. Wyjdź")
    choice = input("Wybór: ")

    if choice == "1":
        user_id = login_user(con)  # id zalogowanego albo None
        if user_id != None:
            user = get_user(con, user_id)
            print("Witaj,", user[0], user[1])

            is_logged = True
            while is_logged == True:  # menu po zalogowaniu
                print("\n1. Pokaż produkty")
                print("\n2. Dodaj do koszyka")
                print("\n3. Pokaż koszyk")
                print("\n4. Usuń z koszyka")
                print("\n5. Kup")
                print("\n6. Historia zakupów")
                print("\n7. Edytuj cenę produktu")
                print("\n0. Wyloguj")
                choice = input("Wybór: ")

                if choice == "1":
                    show_products(con)
                elif choice == "2":
                    put_in_cart(con, user_id)
                elif choice == "3":
                    show_cart(con, user_id)
                elif choice == "4":
                    remove_from_cart(con, user_id)
                elif choice == "5":
                    buy(con, user_id)
                elif choice == "0":
                    is_logged = False  # wraca do glownego menu
                else:
                    print("Zły wybór")
    elif choice == "2":
        register(con)
    elif choice == "3":
        is_finished = True
    else:
        print("Zły wybór")
