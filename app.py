"""Simple todo CLI app with task persistence."""

from pathlib import Path

from src.todo import TodoList, TASKS_FILE


def show_menu() -> None:
    print("\nTodo App")
    print("1. Show pending tasks")
    print("2. Show completed tasks")
    print("3. Add a new task")
    print("4. Complete a task")
    print("5. Save and exit")


def show_tasks(todo: TodoList, completed: bool = False) -> None:
    tasks = todo.get_completed() if completed else todo.get_pending()
    header = "Completed tasks" if completed else "Pending tasks"
    print(f"\n{header}")

    if not tasks:
        print("  No tasks found.")
        return

    for index, task in enumerate(tasks, 1):
        status = "done" if task.done else "open"
        print(f"  {index}. {task.title} [{status}]")


def add_task(todo: TodoList) -> None:
    title = input("Enter task title: ").strip()
    try:
        todo.add_task(title)
        print("Task added.")
    except ValueError as error:
        print(error)


def complete_task(todo: TodoList) -> None:
    if not todo.get_pending():
        print("No pending tasks to complete.")
        return

    show_tasks(todo, completed=False)
    try:
        choice = int(input("Enter task number to complete: "))
        pending_tasks = todo.get_pending()
        task_to_complete = pending_tasks[choice - 1]
        index = todo.tasks.index(task_to_complete)
        todo.complete_task(index)
        print(f"Task '{task_to_complete.title}' completed.")
    except (ValueError, IndexError):
        print("Invalid task number.")


def main() -> None:
    todo = TodoList.load(TASKS_FILE)
    print(f"Loaded {len(todo.tasks)} tasks from {TASKS_FILE}.")

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            show_tasks(todo, completed=False)
        elif choice == "2":
            show_tasks(todo, completed=True)
        elif choice == "3":
            add_task(todo)
        elif choice == "4":
            complete_task(todo)
        elif choice == "5":
            todo.save(TASKS_FILE)
            print(f"Tasks saved to {TASKS_FILE}. Goodbye!")
            break
        else:
            print("Invalid option. Choose 1, 2, 3, 4 or 5.")


if __name__ == "__main__":
    main()
