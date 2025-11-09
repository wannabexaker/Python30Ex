# Turning objects into JSON is like teaching Python to speak plain text.
# Useful when saving class data, API responses, or logs.

import json
from datetime import datetime

# --- Example class ---
class User:
    def __init__(self, user_id, name, joined):
        self.user_id = user_id
        self.name = name
        self.joined = joined

    def __repr__(self):
        return f"User({self.user_id}, {self.name}, {self.joined})"

# Create a few users
users = [
    User(1, "Alice", datetime(2024, 5, 10)),
    User(2, "Bob", datetime(2023, 9, 1))
]

# --- Custom encoder ---
class UserEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, User):
            return {
                "user_id": obj.user_id,
                "name": obj.name,
                "joined": obj.joined.strftime("%Y-%m-%d")
            }
        if isinstance(obj, datetime):
            return obj.strftime("%Y-%m-%d %H:%M:%S")
        return super().default(obj)

# Serialize (Python → JSON string)
json_data = json.dumps(users, cls=UserEncoder, indent=4)
print("Serialized JSON:\n", json_data, "\n")

# --- Deserialize (JSON string → Python objects) ---
def decode_user(dct):
    if "user_id" in dct and "joined" in dct:
        dct["joined"] = datetime.strptime(dct["joined"], "%Y-%m-%d")
        return User(**dct)
    return dct

loaded_users = json.loads(json_data, object_hook=decode_user)
print("Deserialized Python objects:")
for u in loaded_users:
    print(u)

# The result: full cycle of class → JSON → class,
# making Python data portable and human-readable at the same time.