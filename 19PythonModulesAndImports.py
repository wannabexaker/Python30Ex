# Modules are other people's code pretending to be yours.
# Import them and take all the credit.

import math
from datetime import datetime
import random
import os

# math
print("Square root of 49:", math.sqrt(49))
print("Pi constant:", math.pi)

# datetime
print("Current date and time:", datetime.now())

# random
print("Random integer 1–10:", random.randint(1, 10))

# os
print("Current working directory:", os.getcwd())

# Example custom module
# Create a file named mytools.py in the same folder containing:
# def greet(name):
#     print(f"Hello {name}, you imported me correctly.")
#
# Then:
# import mytools
# mytools.greet("Tezas")

# Modules are like toolboxes: you import what you need and pretend you built it yourself.