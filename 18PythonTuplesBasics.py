# Tuples are lists that took a vow of silence.
# They don’t change. Ever.
# Lists are flexible; tuples are stubborn.
# Use tuples when you want commitment.

# Tuple (immutable)
numbers = (1, 2, 3, 4)

# List (mutable)
evens = [0, 2, 4, 6, 8, 10]

# Count how many times '3' appears
print("Count of 3 in tuple:", numbers.count(3))

# Access elements
print("First:", numbers[0])
print("Last:", numbers[-1])

# Convert between list and tuple
as_list = list(numbers)
as_tuple = tuple(evens)
print("Tuple → List:", as_list)
print("List → Tuple:", as_tuple)

# Attempting to modify a tuple results in error:
# numbers[0] = 99  # Uncomment to confirm Python’s disapproval