# Watches a folder and silently moves any new files elsewhere.
# It never complains, never sleeps, and never asks why.

# pip install watchdog

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import os
import time
from datetime import datetime

folder_to_track = "/Users/yourname/Desktop/yourfolder"
folder_destination = "/Users/yourname/Desktop/yourdestination"

class MyHandler(FileSystemEventHandler):
    i = 1

    def on_modified(self, event):
        for filename in os.listdir(folder_to_track):
            if not filename.endswith(".txt"):
                continue
            new_name = f"new_file_{self.i}.txt"
            file_exists = os.path.isfile(os.path.join(folder_destination, new_name))
            while file_exists:
                self.i += 1
                new_name = f"new_file_{self.i}.txt"
                file_exists = os.path.isfile(os.path.join(folder_destination, new_name))
            src = os.path.join(folder_to_track, filename)
            new_dest = os.path.join(folder_destination, new_name)
            os.rename(src, new_dest)
            print(f"[{datetime.now()}] Moved {filename} → {new_name}")

event_handler = MyHandler()
observer = Observer()
observer.schedule(event_handler, folder_to_track, recursive=True)
observer.start()

try:
    while True:
        time.sleep(10)
except KeyboardInterrupt:
    observer.stop()

observer.join()

# Watches a folder like an emotionless security guard.
# Moves any new .txt files to another location without asking.