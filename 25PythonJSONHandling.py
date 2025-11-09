# JSON is how machines gossip about data.
# Python speaks it fluently with the json module.

import json

# --- JSON string to dictionary ---
a = '{"name": "Bob", "languages": "English"}'
y = json.loads(a)  # Deserialize JSON string into Python dict
print("JSON string converted to dict:", y)
print("Name:", y["name"])
print("Language:", y["languages"])
print()

# --- Reading JSON from a file ---
with open("data.json", "r") as f:
    data = json.loads(f.read())

# Iterate through a list inside JSON
for i in data["emp_details"]:
    print(i)
print()

# --- Writing JSON to a file ---
new_data = {"id": 1, "status": "active", "roles": ["admin", "editor"]}
with open("output.json", "w") as f:
    json.dump(new_data, f, indent=4)

print("New JSON file created as output.json")

# --- Example: converting Python object to JSON string ---
user = {"name": "Alice", "age": 25}
json_str = json.dumps(user)
print("Python dict to JSON string:", json_str)