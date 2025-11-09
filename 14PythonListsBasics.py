# Lists store chaos in order. Add, remove, and rearrange things without asking permission.

names = ["John", "Miou", "Gabi", "Alex", "Maria"]

# Replace the first element
names[0] = "Tezas"

# Print the entire list
print(names)

# Access elements from the end
print(names[-2])  # Second from last
print(names[-1])  # Last

# Slice the list (first three elements)
print(names[0:3])

# Add elements
names.append("Nina")
names.insert(2, "Chris")

# Remove elements
names.remove("Alex")
removed = names.pop()  # Removes last element
print("Removed:", removed)

# Membership test
print("Gabi" in names)

# Length
print("Total names:", len(names))

# Iterate through list
for name in names:
    print(name)

# Copy vs reference
copy_names = names.copy()
names.clear()
print("Original cleared:", names)
print("Copy intact:", copy_names)

# Sort and reverse
copy_names.sort()
print("Sorted:", copy_names)
copy_names.reverse()
print("Reversed:", copy_names)

# List comprehension example
numbers = [1, 2, 3, 4, 5]
squared = [n ** 2 for n in numbers]
print("Squared:", squared)