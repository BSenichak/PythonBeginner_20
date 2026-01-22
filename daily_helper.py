tasks = []

def add_task(task):
    tasks.append(task)

def show_tasks():
    if not tasks:
        print("Список справ порожній")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def remove_task(index):
    if 0 <= index < len(tasks) + 1:
        tasks.pop(index - 1)
    else:
        print("Невірний номер")
