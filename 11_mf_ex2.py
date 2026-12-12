# Pythagorean theorem calculator

import math

p = float(input("Enter the length of side P: "))
b = float(input("Enter the length of side B: "))

h = math.sqrt(pow(p, 2) + pow(b, 2))
print(f"The length of the hypotenuse H is: {h}")