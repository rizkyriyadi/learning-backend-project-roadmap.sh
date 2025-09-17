import json
import sys
import os

# File untuk simpan data
DATA_FILE = "tasks.json"

# Load tasks dari file
def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

# Simpan tasks ke file
def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# Generate ID baru
def get_new_id(tasks):
    return max([t["id"] for t in tasks], default=0) + 1

# CRUD + Status
def add_task(description):
    tasks = load_tasks()
    task = {
        "id": get_new_id(tasks),
        "description": description,
        "status": "todo"
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f'Task added successfully (ID: {task["id"]})')

def update_task(task_id, description):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["description"] = description
            save_tasks(tasks)
            print(f"Task {task_id} updated.")
            return
    print("Task not found.")

def delete_task(task_id):
    tasks = load_tasks()
    tasks = [t for t in tasks if t["id"] != task_id]
    save_tasks(tasks)
    print(f"Task {task_id} deleted.")

def change_status(task_id, status):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status
            save_tasks(tasks)
            print(f"Task {task_id} marked as {status}.")
            return
    print("Task not found.")

def list_tasks(status=None):
    tasks = load_tasks()
    if status:
        tasks = [t for t in tasks if t["status"] == status]
    for task in tasks:
        print(f"[{task['id']}] {task['description']} ({task['status']})")


# CLI handling
if __name__ == "__main__":
    args = sys.argv[1:]

    if not args:
        print("Usage: task-cli [add|update|delete|mark-in-progress|mark-done|list]")
        sys.exit(1)

    command = args[0]

    if command == "add":
        add_task(" ".join(args[1:]))
    elif command == "update":
        update_task(int(args[1]), " ".join(args[2:]))
    elif command == "delete":
        delete_task(int(args[1]))
    elif command == "mark-in-progress":
        change_status(int(args[1]), "in-progress")
    elif command == "mark-done":
        change_status(int(args[1]), "done")
    elif command == "list":
        if len(args) > 1:
            list_tasks(args[1])
        else:
            list_tasks()
    else:
        print("Unknown command")
