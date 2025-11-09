# --- Python While Loop Game ---

# Start counter at 1
counter = 1

# Ask user for a number to increment by
i = float(input("Write a number to reach 69: "))

# Loop until counter equals 69
while counter != 69:
    print("Add Sugar")
    counter = counter + i

    # Stop if we go over 69
    if counter > 69:
        print("You lost, try again.")
        break
else:
    # This runs only if the while condition ends naturally (exactly hits 69)
    print("Wow, you hit 69 -->", counter, "<-- Well done.")
