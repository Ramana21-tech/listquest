"""To-Do List in Memory: ListQuest Level 4.

Tasks live in a plain Python list. Nothing is saved to disk, so the list
disappears when the program ends (that is what "in memory" means).
"""

todos = []


def add_task(task):
    """Add a task to the end of the list."""
    task = task.strip()
    if not task:
        print("Task cannot be empty.")
        return
    todos.append(task)
    print(f"Added: {task}")


def remove_task(number):
    """Remove a task by its number as shown in view_tasks (starts at 1)."""
    index = number - 1
    if 0 <= index < len(todos):
        removed = todos.pop(index)
        print(f"Removed: {removed}")
    else:
        print(f"No task numbered {number}.")


def view_tasks():
    """Print every task with its number."""
    if not todos:
        print("Nothing to do!")
        return
    for number, task in enumerate(todos, 1):
        print(f"{number}. {task}")


def main():
    menu = "\n1) Add  2) Remove  3) View  4) Quit"
    while True:
        print(menu)
        choice = input("Choose: ").strip()
        if choice == "1":
            add_task(input("Task: "))
        elif choice == "2":
            try:
                remove_task(int(input("Task number: ")))
            except ValueError:
                print("Please enter a number.")
        elif choice == "3":
            view_tasks()
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
