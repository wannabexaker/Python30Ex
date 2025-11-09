# --- Python Math Operators ---

# Basic arithmetic operations
print(10 + 3)   # Addition → 13
print(10 - 3)   # Subtraction → 7
print(10 * 3)   # Multiplication → 30

# Division examples
print(10 / 3)   # Regular division → returns float (3.333...)
print(10 // 3)  # Floor division → returns integer (3)

# Modulus: returns the remainder of division
print(10 % 3)   # 10 divided by 3 leaves remainder 1

# Exponentiation: 10 raised to the power of 3
print(10 ** 3)  # 1000

# Variable examples
x = 10
y = 7

# Multiply y by x
y = y * x

# Increase x by 3
x = x + 3

# Add y to x
x = x + y

# Shorthand operations
x -= 3   # same as x = x - 3
x /= 3   # same as x = x / 3
x *= 3   # same as x = x * 3

# Display final results
print(x)
print(y)

# --- Extra Learning Notes ---

# Order of operations (PEMDAS): parentheses, exponents, multiplication/division, addition/subtraction
print(10 + 3 * 2)    # 16 → multiplication happens first
print((10 + 3) * 2)  # 26 → parentheses change the order

# Increment and decrement examples
x += 1  # same as x = x + 1
x -= 1  # same as x = x - 1
print("After simple increment/decrement, x =", x)
