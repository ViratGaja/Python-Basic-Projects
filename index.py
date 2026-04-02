import json
import os

FILE_NAME = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as f:
                return json.load(f)
        except:
            return []
    return []

# Save tasks to file
def save_tasks(tasks):
    try:
        with open(FILE_NAME, "w") as f:
            json.dump(tasks, f)
    except:
        print("Error saving tasks")

# Add task
def add_task(tasks):
    task = input("Enter task: ")
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)
    print("Task added!")

# View tasks
def view_tasks(tasks):
    if not tasks:
        print("No tasks available")
        return

    for i, t in enumerate(tasks):
        status = "✔" if t["done"] else "✘"
        print(f"{i}. {t['task']} [{status}]")

# Delete task
def delete_task(tasks):
    try:
        index = int(input("Enter index to delete: "))
        tasks.pop(index)
        save_tasks(tasks)
        print("Task deleted!")
    except:
        print("Invalid index")

# Mark task as done
def mark_done(tasks):
    try:
        index = int(input("Enter index to mark done: "))
        tasks[index]["done"] = True
        save_tasks(tasks)
        print("Task marked as completed!")
    except:
        print("Invalid index")

# Main program
def main():
    tasks = load_tasks()

    while True:
        print("\n--- TODO MENU ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark as Done")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()