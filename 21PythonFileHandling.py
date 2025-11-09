# Files are loyal. They remember everything you write and never forget,
# unless you open them in write mode.

import os

# --- Writing to a file ---
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("This is a new file.\n")
    file.write("Python wrote this line without supervision.\n")

# --- Reading a file ---
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print("File content:\n", content)

# --- Appending to the same file ---
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("Another line appended silently.\n")

# --- Reading again to confirm ---
with open("notes.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())

# --- Checking if file exists ---
if os.path.exists("notes.txt"):
    print("File exists and behaves as expected.")
else:
    print("File not found. Panic mildly.")

# --- Creating multiple files as a loop example ---
for i in range(3):
    with open(f"log_{i}.txt", "w", encoding="utf-8") as f:
        f.write(f"Log file {i}\n")

print("Created 3 log files without ceremony.")
