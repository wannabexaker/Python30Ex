# --- Python List Operations ---

# Lists hold ordered collections of items.
# Here: simple numeric list.
numbers = [1, 2, 3, 4, 5]
print(numbers)

# Insert adds an element at a specific position.
numbers.insert(0, -1)  # Add -1 at the beginning
print(numbers)

# Remove deletes the first matching element.
numbers.remove(3)
print(numbers)

# len() returns the number of items in the list.
print("Length:", len(numbers))

# Membership check returns True or False.
print("1 in list:", 1 in numbers)
print("10 in list:", 10 in numbers)

# clear() wipes the list completely.
numbers.clear()
print("After clear:", numbers)

# --- Bonus examples for completeness ---

# Append adds to the end.
numbers = [1, 2, 3]
numbers.append(4)
print("After append:", numbers)

# pop() removes the last element and returns it.
last = numbers.pop()
print("Popped element:", last)
print("Remaining:", numbers)

# Sort and reverse (for those who like order)
numbers = [5, 1, 7, 2]
numbers.sort()
print("Sorted:", numbers)
numbers.reverse()
print("Reversed:", numbers)

# Lists are flexible, but with great flexibility comes great responsibility.