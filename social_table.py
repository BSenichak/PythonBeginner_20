socials = {}

def add_social(name, link):
    socials[name] = link

def remove_social(name):
    socials.pop(name, None)

def show_table():
    print("Соціальні мережі:")
    for name, link in socials.items():
        print(f"{name} – {link}")

def app():
    while True:
        print("\n1 - Додати\n2 - Видалити\n3 - Показати\n0 - Вийти")
        choice = input("Вибір: ")
    
        if choice == "1":
            n = input("Назва: ")
            l = input("Посилання: ")
            add_social(n, l)
        elif choice == "2":
            n = input("Назва: ")
            remove_social(n)
        elif choice == "3":
            show_table()
        elif choice == "0":
            break
