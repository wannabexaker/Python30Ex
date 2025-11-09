# A while loop repeats until you tell it to stop.
# Like a polite robot waiting for permission to shut down.

i = 2
while i <= 10:
    print(i * '*')
    i += 1

# Counting example
count = 1
while count <= 5:
    print("Count:", count)
    count += 1

# break and continue
x = 0
while True:
    x += 1
    if x == 3:
        continue
    if x > 5:
        break
    print("x =", x)

# while...else executes if loop ends normally
n = 0
while n < 3:
    print("Running:", n)
    n += 1
else:
    print("Loop completed without interruption.")
