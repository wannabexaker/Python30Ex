# The Final Boss 2.
# A task manager that tracks promises you make and forget to keep.

import os
import json
from datetime import datetime

TASKS_FILE = "tasks.json"
TASK_LOG = "tasks_log.txt"


class Logger:
    @staticmethod
    def log(message: str) -> None:
        """Write timestamped messages to the log file."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(TASK_LOG, "a", encoding="utf-8") as log:
            log.write(f"[{timestamp}] {message}\n")


class TaskManager:
    def __init__(self, file_path: str = TASKS_FILE) -> None:
        """Initialize the Task Manager and ensure the JSON file exists."""
        self.file_path = file_path
        if not os.path.exists(file_path):
            self._save({"tasks": []})
            Logger.log("Created new task database.")
        else:
            Logger.log("Loaded existing task database.")

    def _load(self) -> dict:
        with open(self.file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save(self, data: dict) -> None:
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def _next_id(self, tasks: list[dict]) -> int:
        return max((t["id"] for t in tasks), default=0) + 1

    def add_task(self, title: str, description: str, priority: str = "normal") -> None:
        """Add a new task with metadata."""
        try:
            data = self._load()
            new_task = {
                "id": self._next_id(data["tasks"]),
                "title": title,
                "description": description,
                "priority": priority.lower(),
                "status": "pending",
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "updated_at": None,
            }
            data["tasks"].append(new_task)
            self._save(data)
            Logger.log(f"Added task '{title}' [{priority}]")
            print("Task added successfully.")
        except Exception as e:
            Logger.log(f"Error adding task: {e}")
            print("Something went wrong while adding the task.")

    def list_tasks(self, only_pending: bool = False) -> None:
        """Display all tasks, optionally filter only pending ones."""
        try:
            data = self._load()
            tasks = (
                [t for t in data["tasks"] if t["status"] == "pending"]
                if only_pending
                else data["tasks"]
            )
            if not tasks:
                print("No tasks found.")
                return
            print()
            for t in tasks:
                print(
                    f"{t['id']}. {t['title']} "
                    f"[{t['priority']}] - {t['status']} "
                    f"(created: {t['created_at']})"
                )
            Logger.log("Listed tasks.")
        except Exception as e:
            Logger.log(f"Error listing tasks: {e}")
            print("Unable to read tasks.")

    def mark_done(self, task_id: int) -> None:
        """Mark a specific task as completed."""
        try:
            data = self._load()
            found = False
            for t in data["tasks"]:
                if t["id"] == task_id:
                    t["status"] = "done"
                    t["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    found = True
                    break
            if not found:
                print("No task found with that ID.")
                return
            self._save(data)
            Logger.log(f"Marked task {task_id} as done.")
            print("Task marked as done.")
        except Exception as e:
            Logger.log(f"Error marking done: {e}")
            print("Unable to update task.")

    def delete_task(self, task_id: int) -> None:
        """Remove a task by ID."""
        try:
            data = self._load()
            before = len(data["tasks"])
            data["tasks"] = [t for t in data["tasks"] if t["id"] != task_id]
            self._save(data)
            if before == len(data["tasks"]):
                print("No task with that ID.")
            else:
                print("Task deleted.")
            Logger.log(f"Deleted task {task_id}.")
        except Exception as e:
            Logger.log(f"Error deleting task: {e}")
            print("Error deleting task.")

    def stats(self) -> None:
        """Show task statistics."""
        try:
            data = self._load()
            total = len(data["tasks"])
            done = sum(t["status"] == "done" for t in data["tasks"])
            pending = total - done
            print("\nTask Statistics:")
            print(f"Total:   {total}")
            print(f"Pending: {pending}")
            print(f"Done:    {done}")
            Logger.log("Displayed task statistics.")
        except Exception as e:
            Logger.log(f"Error getting stats: {e}")
            print("Error fetching statistics.")


def main() -> None:
    manager = TaskManager()

    while True:
        print("\n--- JSON Task Manager ---")
        print("1. Add Task")
        print("2. List All Tasks")
        print("3. List Pending Tasks")
        print("4. Mark Task as Done")
        print("5. Delete Task")
        print("6. Show Stats")
        print("7. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            title = input("Title: ").strip()
            desc = input("Description: ").strip()
            priority = input("Priority (low/normal/high): ").strip() or "normal"
            manager.add_task(title, desc, priority)

        elif choice == "2":
            manager.list_tasks()

        elif choice == "3":
            manager.list_tasks(only_pending=True)

        elif choice == "4":
            try:
                manager.mark_done(int(input("Enter task ID: ")))
            except ValueError:
                print("Invalid ID.")

        elif choice == "5":
            try:
                manager.delete_task(int(input("Enter task ID: ")))
            except ValueError:
                print("Invalid ID.")

        elif choice == "6":
            manager.stats()

        elif choice == "7":
            Logger.log("Program exited by user.")
            print("Goodbye.")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()