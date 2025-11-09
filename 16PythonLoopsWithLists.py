# Loops are like caffeine — powerful, but overuse makes things messy.

numbers = [1, 2, 3, 4, 5]

# Basic for loop
for item in numbers:
    print(item)

# Manual while loop
i = 0
while i < len(numbers):
    print(numbers[i])
    i += 1

# --- Control statements: break & continue ---

for n in numbers:
    if n == 3:
        continue  # skip 3
    if n == 5:
        break     # stop at 5
    print("Filtered value:", n)

# --- Built-in functions with lists ---

print("Sum:", sum(numbers))
print("Max:", max(numbers))
print("Min:", min(numbers))

# Manual versions (because control freaks exist)
total = 0
for n in numbers:
    total += n
print("Manual sum:", total)

# --- List comprehension: compact loop ---

squared = [n ** 2 for n in numbers]
print("Squared numbers:", squared)

# --- Nested loop example ---

pairs = []
for x in [1, 2, 3]:
    for y in [10, 20]:
        pairs.append((x, y))
print("Pairs:", pairs)