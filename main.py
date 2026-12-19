
from task_manager import add_task, complete_task, load_tasks

while True:
    choice = input("\n1.Add 2.List 3.Complete 4.Exit: ")
    if choice == "1":
        try:
            add_task(input("Task: "))
        except ValueError as e:
            print(e)
    elif choice == "2":
        for t in load_tasks():
            print(t["id"], t["title"], "✅" if t["done"] else "❌")
    elif choice == "3":
        number = input("Task ID: ")
        if not (number.isdecimal() and complete_task(int(number))):
            print("Task kedaikkala")
    elif choice == "4":
        break