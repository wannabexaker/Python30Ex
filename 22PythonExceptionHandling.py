# Programs crash because humans make mistakes.
# Exception handling exists to make the program pretend everything is fine.

# --- Basic try/except ---
try:
    value = int(input("Enter a number: "))
    result = 10 / value
    print("Result:", result)
except ValueError:
    print("That wasn’t a number. Nice try.")
except ZeroDivisionError:
    print("Division by zero. Bold move.")
except Exception as e:
    print("Something unexpected happened:", e)

# --- Using finally ---
try:
    file = open("example.txt", "w")
    file.write("Testing exception handling.\n")
finally:
    file.close()
    print("File closed. Whether it failed or not.")

# --- Raising exceptions manually ---
def withdraw(amount):
    if amount <= 0:
        raise ValueError("Amount must be positive.")
    print(f"Withdrew {amount} units successfully.")

try:
    withdraw(-10)
except ValueError as e:
    print("Validation failed:", e)

# --- Example: combined file I/O + exception handling ---
try:
    with open("data.txt", "r") as f:
        data = f.read()
        print("Data length:", len(data))
except FileNotFoundError:
    print("data.txt not found. Pretend you saw this coming.")