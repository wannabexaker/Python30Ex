# --- Python Weight Converter ---

weight = float(input("Weight: "))
unit = input("Write (K) for Kg or (L) for Lbs: ").strip().upper()

kg = weight * 0.45359237
lb = weight / 0.45359237

# Include Greek letters too, because some users may type 'Κ' or 'Λ'
# instead of the Latin 'K' or 'L' when using a Greek keyboard layout.
if unit in ["K", "Κ"]:
    print(f"You are {weight:.2f} Kg, equal to {lb:.2f} Lbs.")
elif unit in ["L", "Λ"]:
    print(f"You are {weight:.2f} Lbs, equal to {kg:.2f} Kg.")
else:
    print("Invalid unit. Please enter K or L.")

# Example run:
# Weight: 70
# Write (K) for Kg or (L) for Lbs: Κ
# You are 70 Kg, equal to 154.32 Lbs.
