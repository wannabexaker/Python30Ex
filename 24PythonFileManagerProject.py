# A small file manager that reads, writes, moves, and logs what it does.
# It performs work quietly, like every good automation script should.

import os
import shutil
from datetime import datetime

class FileManager:
    def __init__(self, base_path):
        self.base_path = base_path
        self.log_file = os.path.join(base_path, "file_log.txt")
        self.ensure_path()

    def ensure_path(self):
        if not os.path.exists(self.base_path):
            os.makedirs(self.base_path)
            self._log("Created base directory.")
        else:
            self._log("Base directory already exists.")

    def create_file(self, name, content=""):
        file_path = os.path.join(self.base_path, name)
        with open(file_path, "w") as f:
            f.write(content)
        self._log(f"Created file: {name}")

    def read_file(self, name):
        file_path = os.path.join(self.base_path, name)
        if os.path.exists(file_path):
            with open(file_path, "r") as f:
                data = f.read()
            self._log(f"Read file: {name}")
            return data
        else:
            self._log(f"Attempted to read missing file: {name}")
            return None

    def move_file(self, name, destination):
        src = os.path.join(self.base_path, name)
        dest = os.path.join(destination, name)
        if not os.path.exists(destination):
            os.makedirs(destination)
        if os.path.exists(src):
            shutil.move(src, dest)
            self._log(f"Moved {name} to {destination}")
        else:
            self._log(f"Failed to move missing file: {name}")

    def delete_file(self, name):
        file_path = os.path.join(self.base_path, name)
        if os.path.exists(file_path):
            os.remove(file_path)
            self._log(f"Deleted file: {name}")
        else:
            self._log(f"Attempted to delete missing file: {name}")

    def list_files(self):
        files = os.listdir(self.base_path)
        self._log("Listed files.")
        return files

    def _log(self, message):
        with open(self.log_file, "a") as log:
            log.write(f"[{datetime.now()}] {message}\n")

# --- Example usage ---
fm = FileManager("test_files")

fm.create_file("example.txt", "Hello world.")
fm.read_file("example.txt")
fm.create_file("to_move.txt", "Temporary data.")
fm.move_file("to_move.txt", "test_files/moved")
fm.list_files()
fm.delete_file("example.txt")

print("File operations completed. Logs saved in file_log.txt.")