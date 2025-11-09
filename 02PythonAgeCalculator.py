# --- Python Age Calculator ---

# Ask the user for their birth year
byear = input("When were you born? ").strip()

# Store a message for invalid input
vlk = "That doesn’t look like a valid birth year!"

# Calculate age (assuming current year 2022)
age = 2022 - int(byear)

# Check if the year is within a logical range
if 1920 <= int(byear) <= 2022:
    print("Wow, you turned", age, "years old!")
else:
    print(vlk)