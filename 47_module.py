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
import zzz

print(zzz.pi)
print(zzz.square(5))
print(zzz.cube(3))
print(zzz.circumference(4))
print(zzz.area(4))
