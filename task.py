# todo.py

TASKS_FILE = "tasks.txt"

# --- Utility functions ---
def load_tasks():
    """Load tasks from file into a list"""
    try:
        with open(TASKS_FILE, "r") as f:
            tasks = f.read().splitlines()
    except FileNotFoundError:
        tasks = []
    return tasks

def save_tasks(tasks):
    """Save tasks from list into file"""
    with open(TASKS_FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")

# --- Core functionality ---
def view_tasks(tasks):
    if not tasks:
        print("✅ No tasks yet.")
    else:
        print("\n📋 Your To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
    print()

def add_task(tasks):
    task = input("Enter a new task: ")
    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Task '{task}' added!\n")

def remove_task(tasks):
    view_tasks(tasks)
    try:
        task_num = int(input("Enter task number to remove: "))
        removed = tasks.pop(task_num - 1)
        save_tasks(tasks)
        print(f"❌ Task '{removed}' removed!\n")
    except (ValueError, IndexError):
        print("⚠️ Invalid task number!\n")

# --- Main Loop ---
def main():
    tasks = load_tasks()
    while True:
        print("=== To-Do List Application ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("👋 Exiting To-Do List. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice, please try again.\n")


if __name__ == "__main__":
    main()
