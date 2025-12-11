# taskcli.py
import json
import os
import sys
from tasks.models import Task

DATA_FILE = "data/tasks.json"

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            return []
    return [Task.from_dict(item) for item in data]

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump([task.to_dict() for task in tasks], f, indent=4)

def add_task(description):
    tasks = load_tasks()
    new_task = Task(description)
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task added: {new_task.description} (ID: {new_task.id})")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python taskcli.py add <task_description>")
        sys.exit()

    command = sys.argv[1]

    if command == "add":
        description = " ".join(sys.argv[2:])
        add_task(description)

