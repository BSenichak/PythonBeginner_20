from math import pi

def geometry():
    print("1 — Площа кола")
    print("2 — Площа прямокутника")
    print("3 — Площа трикутника")
    choice = input("Ваш вибір: ")

    if choice == "1":
        r = float(input("Радіус: "))
        print(f"Площа кола = {pi * r ** 2:.2f}")
    elif choice == "2":
        a = float(input("Сторона a: "))
        b = float(input("Сторона b: "))
        print(f"Площа прямокутника = {a * b}")
    elif choice == "3":
        a = float(input("Сторона a: "))
        b = float(input("Сторона b: "))
        c = float(input("Сторона c: "))
        p = (a + b + c) / 2
        print(f"Площа трикутника = {p * (p - a) * (p - b) * (p - c):.2f}")
    else:
        print("Невірний вибір")