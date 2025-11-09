# --- Python Input Validation Example ---

# Infinite loop until valid input is provided
while True:
    try:
        D = int(input("Please enter a number in cm: "))
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        continue

    # Check for negative numbers
    if D < 0:
        print("Negative values are not accepted. Try again.")
        continue
    else:
        break  # Valid value entered

# Evaluate the number range
if D <= 14:
    print("Compact and efficient.")
elif D <= 18:
    print("Standard issue, balanced performance.")
elif D <= 25:
    print("Now that’s the premium tier.")
else:
    print("Statistically improbable. Congratulations.")