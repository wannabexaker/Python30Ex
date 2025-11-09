# --- Python If / Elif / Else Example ---

temperature = 9

# Conditional chain: only one branch executes
if temperature > 35:
    print("Hot day detected. Hydration recommended.")
elif temperature > 20:
    print("Perfect temperature. Optimal human performance possible.")
elif temperature > 10:
    print("Cool weather. Light jacket advised.")
elif temperature < 0:
    print("Extreme cold. Evacuation protocol suggested.")
else:
    print("Mild chill. Deep breath, stay calm.")

print("Done! Temperature is", temperature, "Celsius.")
