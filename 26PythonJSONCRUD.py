# JSON files act like digital notebooks — structured, tidy, and easily editable.
# This script shows how to Create, Read, Update, and Delete (CRUD) JSON data.

import json
import os

file_name = "users.json"

# --- CREATE ---
# Start with some data
users = {
    "users": [
        {"id": 1, "name": "Alice", "role": "admin"},
        {"id": 2, "name": "Bob", "role": "editor"}
    ]
}

# Save data to JSON file
with open(file_name, "w") as f:
    json.dump(users, f, indent=4)
print("File created with initial user data.\n")

# --- READ ---
if os.path.exists(file_name):
    with open(file_name, "r") as f:
        data = json.load(f)
    print("Current data in file:")
    for u in data["users"]:
        print(u)
print()

# --- UPDATE ---
# Add a new user
new_user = {"id": 3, "name": "Charlie", "role": "viewer"}
data["users"].append(new_user)

# Modify an existing one
for u in data["users"]:
    if u["name"] == "Bob":
        u["role"] = "manager"

# Save changes
with open(file_name, "w") as f:
    json.dump(data, f, indent=4)
print("User data updated.\n")

# --- DELETE ---
# Remove user by name
data["users"] = [u for u in data["users"] if u["name"] != "Alice"]

with open(file_name, "w") as f:
    json.dump(data, f, indent=4)
print("Removed 'Alice' from records.\n")

# --- Display final content ---
with open(file_name, "r") as f:
    print("Final JSON data:")
    print(f.read())