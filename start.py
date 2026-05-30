from src.functions import (
    init_db,
    import_films, import_people, import_planets, import_starships,
    show_films, show_people, show_planets, show_starships
)

init_db()

running = True
while running:
    print("\n=== ГОЛОВНЕ МЕНЮ ===")
    print("1. Імпорт даних")
    print("2. Показати дані")
    print("0. Вихід")
    choice = input("Ваш вибір: ")

    if choice == "1":
        print("\n--- Імпорт ---")
        print("1. Films")
        print("2. People")
        print("3. Planets")
        print("4. Starships")
        print("5. Все")
        sub = input("Ваш вибір: ")
        if sub == "1":
            import_films()
        elif sub == "2":
            import_people()
        elif sub == "3":
            import_planets()
        elif sub == "4":
            import_starships()
        elif sub == "5":
            import_films()
            import_people()
            import_planets()
            import_starships()

    elif choice == "2":
        print("\n--- Показати ---")
        print("1. Films")
        print("2. People")
        print("3. Planets")
        print("4. Starships")
        sub = input("Ваш вибір: ")
        if sub == "1":
            show_films()
        elif sub == "2":
            show_people()
        elif sub == "3":
            show_planets()
        elif sub == "4":
            show_starships()

    elif choice == "0":
        print("До побачення!")
        running = False
