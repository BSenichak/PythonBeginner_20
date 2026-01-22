shopping = {}

def add_item(item, count):
    shopping[item] = count

def remove_item(item: str):
    if item in shopping:
        del shopping[item]
    else:
        print("Товар не знайдено")

def show_list():
    print("Список покупок:")
    for item, count in shopping.items() :
        print(f"- {item} ({count} шт.)")
