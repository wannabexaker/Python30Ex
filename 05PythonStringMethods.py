# Strings are like people: they can change case, replace parts of themselves,
# and still insist they’re the same thing.

# Create a text variable
course = "Take the marbles"

# Find the position of a specific character (returns -1 if not found)
print(course.find('x'))

# Replace part of the text with something else
print(course.replace('marbles', 'oranges'))

# Check if a word exists in the text (case-sensitive)
print('Take' in course)

# Print text in uppercase
print(course.upper())

# Print text in lowercase
print(course.lower())

# Print original text unchanged
print(course)

# --- Extra string tricks ---

# Split into list of words
print(course.split())

# Capitalize first letter of each word
print(course.title())

# Remove spaces at start and end (not that it matters here)
print(course.strip())

# Check if text is numeric
print("12345".isdigit())

# Check string length
print("Length:", len(course))