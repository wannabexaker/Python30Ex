# A simple data store built entirely on JSON.
# It remembers everything, never complains, and doesn't need a database.

import json
import os
from datetime import datetime

DATA_FILE = "datastore.json"

class DataStore:
    def __init__(self, file_path=DATA_FILE):
        self.file_path = file_path
        if not os.path.exists(file_path):
            self._write_json({"records": []})
        print("Data store initialized.")

    def _read_json(self):
        with open(self.file_path, "r") as f:
            return json.load(f)

    def _write_json(self, data):
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)

    def add_record(self, name, value):
        data = self._read_json()
        record = {
            "id": len(data["records"]) + 1,
            "name": name,
            "value": value,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        data["records"].append(record)
        self._write_json(data)
        print(f"Added record: {record}")

    def list_records(self):
        data = self._read_json()
        for record in data["records"]:
            print(record)

    def update_record(self, record_id, new_value):
        data = self._read_json()
        for record in data["records"]:
            if record["id"] == record_id:
                record["value"] = new_value
                record["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self._write_json(data)
                print(f"Updated record {record_id}")
                return
        print("Record not found.")

    def delete_record(self, record_id):
        data = self._read_json()
        data["records"] = [r for r in data["records"] if r["id"] != record_id]
        self._write_json(data)
        print(f"Deleted record {record_id} if it existed.")

# --- Example usage ---
store = DataStore()
store.add_record("Temperature", "21°C")
store.add_record("Humidity", "48%")
store.update_record(1, "22°C")
store.list_records()
store.delete_record(2)
store.list_records()