# module = a file containing code you want to include in your program
#         use 'import' to include a module (built-in or your own) 
#         useful to break up a large program reusable seperate files

# print(help("modules"))

# import math

# import math as m
# print(m.pi)  # prints the value of pi

# from math import pi
# print(pi)

"""Importing your own module"""
import example

print(example.pi)
print(example.square(5))
print(example.cube(3))
print(example.circumference(4))
print(example.area(4))
