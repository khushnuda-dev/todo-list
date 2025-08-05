FILENAME = "tasks.txt"

def load_tasks():
    try:
        with open(FILENAME, "r") as f:
            return [line.strip() for line in f]
    except:
        return []

def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        for t in tasks:+
            f.write(t + "\n")

tasks = load_tasks()

while True:
    print("\n1. View Tasks\n2. Add Task\n3. Delete Task\n4. Exit")
    choice = input("Choose (1-4): ")

    if choice == "1":
        if tasks:
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")
        else:
            print("No tasks yet!")

    elif choice == "2":
        t = input("Enter task: ").strip()
        if t:
            tasks.append(t)
            save_tasks(tasks)
            print("Task added.")
        else:
            print("Empty task not added.")

    elif choice == "3":
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")
        try:
            n = int(input("Enter task number to delete: "))
            if 1 <= n <= len(tasks):
                removed = tasks.pop(n - 1)
                save_tasks(tasks)
                print(f"Deleted: {removed}")
            else:
                print("Invalid number.")
        except:
            print("Enter a valid number.")

    elif choice == "4":
        print("Bye!")
        break

    else:
        print("Invalid option.")