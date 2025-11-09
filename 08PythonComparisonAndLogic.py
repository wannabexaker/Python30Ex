# --- Python Comparison and Logic Operators ---

price = 25
price2 = 11

# Logical AND: both expressions must be True
print(price > 10 and price < 30)   # True

# Logical OR: at least one must be True
print(price2 < 10 or price2 > 30)  # False

# Logical NOT: inverts a boolean value
print(not price2 < 10)             # True

# Chained comparison (Python syntax shortcut)
print(10 < price < 30)             # True, equivalent to (price > 10 and price < 30)

# Multi-chain example
print(5 < price2 < 20)             # True
