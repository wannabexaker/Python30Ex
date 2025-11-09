# The Final Boss.
# Combines file handling, JSON, classes, exceptions, and logging.
# It never crashes — it just reports your mistakes politely.

import os
import json
from datetime import datetime

DATA_FILE = "user_data.json"
LOG_FILE = "activity_log.txt"

class Logger:
    @staticmethod
    def log(message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(LOG_FILE, "a") as log:
            log.write(f"[{timestamp}] {message}\n")

class UserManager:
    def __init__(self, data_file=DATA_FILE):
        self.data_file = data_file
        if not os.path.exists(data_file):
            self._save_data({"users": []})
            Logger.log("Created new data file.")
        else:
            Logger.log("Loaded existing data file.")

    def _load_data(self):
        with open(self.data_file, "r") as f:
            return json.load(f)

    def _save_data(self, data):
        with open(self.data_file, "w") as f:
            json.dump(data, f, indent=4)

    def add_user(self, name, email):
        try:
            data = self._load_data()
            new_user = {
                "id": len(data["users"]) + 1,
                "name": name,
                "email": email,
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            data["users"].append(new_user)
            self._save_data(data)
            Logger.log(f"Added user: {name}")
            print(f"User {name} added successfully.")
        except Exception as e:
            Logger.log(f"Error adding user: {e}")
            print("Something went wrong while adding the user.")

    def list_users(self):
        try:
            data = self._load_data()
            print("\nCurrent Users:")
            for u in data["users"]:
                print(f"- {u['id']}: {u['name']} ({u['email']})")
            Logger.log("Listed all users.")
        except Exception as e:
            Logger.log(f"Error listing users: {e}")
            print("Unable to list users.")

    def delete_user(self, user_id):
        try:
            data = self._load_data()
            before = len(data["users"])
            data["users"] = [u for u in data["users"] if u["id"] != user_id]
            after = len(data["users"])
            if before == after:
                print("No user with that ID.")
            else:
                self._save_data(data)
                print(f"User {user_id} deleted.")
            Logger.log(f"Attempted to delete user {user_id}.")
        except Exception as e:
            Logger.log(f"Error deleting user: {e}")
            print("Something went wrong during deletion.")

# --- Application Loop ---
manager = UserManager()

while True:
    print("\n--- JSON User Manager ---")
    print("1. Add User")
    print("2. List Users")
    print("3. Delete User")
    print("4. Exit")

    choice = input("Select an option: ").strip()

    if choice == "1":
        name = input("Enter name: ").strip()
        email = input("Enter email: ").strip()
        manager.add_user(name, email)

    elif choice == "2":
        manager.list_users()

    elif choice == "3":
        try:
            user_id = int(input("Enter user ID to delete: "))
            manager.delete_user(user_id)
        except ValueError:
            print("Invalid ID. Must be a number.")

    elif choice == "4":
        Logger.log("Program exited by user.")
        print("Goodbye.")
        break

    else:
        print("Invalid choice. Try again.")