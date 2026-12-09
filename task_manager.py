import csv
import os
from datetime import datetime

FILE_NAME = "tasks.csv"
FIELDS = [
    "task_id", "title", "category", "priority",
    "status", "estimated_mins", "created_date", "completed_date"
]
VALID_CATEGORIES = ["Work", "Study", "Personal", "Health"]
VALID_PRIORITIES = ["High", "Medium", "Low"]


def initialize_storage():
    """Creates tasks.csv with headers if it does not exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def load_tasks():
    """Reads all task records from the CSV file."""
    initialize_storage()
    with open(FILE_NAME, mode="r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_tasks(tasks):
    """Writes updated task records back to the CSV file."""
    with open(FILE_NAME, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(tasks)


def add_task(title, category, priority, estimated_mins):
    """Validates inputs and appends a new task record."""
    if not title or not title.strip():
        raise ValueError("Task title cannot be empty.")
    if category not in VALID_CATEGORIES:
        raise ValueError(f"Invalid category. Choose from {VALID_CATEGORIES}.")
    if priority not in VALID_PRIORITIES:
        raise ValueError(f"Invalid priority. Choose from {VALID_PRIORITIES}.")
    if estimated_mins <= 0 or estimated_mins > 1440:
        raise ValueError("Estimated minutes must be between 1 and 1440.")

    tasks = load_tasks()
    new_id = str(max([int(t["task_id"]) for t in tasks], default=0) + 1)

    new_task = {
        "task_id": new_id,
        "title": title.strip(),
        "category": category,
        "priority": priority,
        "status": "Pending",
        "estimated_mins": str(estimated_mins),
        "created_date": datetime.now().strftime("%Y-%m-%d"),
        "completed_date": ""
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"\n[SUCCESS] Task '{title.strip()}' added with ID: {new_id}")


def update_task(task_id, new_status=None, new_priority=None):
    """Updates status or priority of an existing task by ID."""
    tasks = load_tasks()
    for task in tasks:
        if task["task_id"] == str(task_id):
            if new_status:
                if new_status not in ["Pending", "Completed"]:
                    raise ValueError("Status must be 'Pending' or 'Completed'.")
                task["status"] = new_status
                task["completed_date"] = (
                    datetime.now().strftime("%Y-%m-%d")
                    if new_status == "Completed" else ""
                )
            if new_priority:
                if new_priority not in VALID_PRIORITIES:
                    raise ValueError(f"Priority must be one of {VALID_PRIORITIES}.")
                task["priority"] = new_priority

            save_tasks(tasks)
            print(f"\n[SUCCESS] Task ID {task_id} updated successfully.")
            return
    raise LookupError(f"Task with ID '{task_id}' does not exist.")


def delete_task(task_id):
    """Deletes a task record by its ID."""
    tasks = load_tasks()
    filtered = [t for t in tasks if t["task_id"] != str(task_id)]
    if len(filtered) == len(tasks):
        raise LookupError(f"Task with ID '{task_id}' does not exist.")
    save_tasks(filtered)
    print(f"\n[SUCCESS] Task ID {task_id} has been deleted.")


def search_tasks(keyword):
    """Searches tasks matching a keyword in title, category, or status."""
    if not keyword.strip():
        raise ValueError("Search keyword cannot be empty.")
    tasks = load_tasks()
    kw = keyword.strip().lower()
    matches = [
        t for t in tasks
        if kw in t["title"].lower()
        or kw in t["category"].lower()
        or kw in t["status"].lower()
    ]
    display_tasks(matches)


def display_tasks(tasks=None):
    """Displays tasks in a clean formatted console table."""
    if tasks is None:
        tasks = load_tasks()
    if not tasks:
        print("\n[INFO] No matching tasks found.")
        return

    header = f"{'ID':<4} | {'Title':<30} | {'Category':<9} | {'Priority':<8} | {'Status':<10} | {'Mins':<5} | {'Created':<10}"
    print("\n" + "=" * len(header))
    print(header)
    print("-" * len(header))
    for t in tasks:
        print(
            f"{t['task_id']:<4} | {t['title'][:29]:<30} | {t['category']:<9} | "
            f"{t['priority']:<8} | {t['status']:<10} | {t['estimated_mins']:<5} | {t['created_date']:<10}"
        )
    print("=" * len(header))