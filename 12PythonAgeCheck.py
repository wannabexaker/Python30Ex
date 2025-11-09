# --- Python Age Check ---

# Loop until a valid non-negative integer is entered
while True:
    try:
        age = int(input("Please enter your age: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if age < 0:
        print("Age cannot be negative. Try again.")
        continue
    else:
        break  # Valid input received

# Check voting eligibility
if age >= 18:
    print("You are allowed to vote in Greece.")
else:
    print("You are not allowed to vote in Greece yet.")
