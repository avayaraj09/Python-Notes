# variable scope = where a variable is visible and accessible
# scope resolution =(LEGB) Local -> Enclosed -> Global -> Built-in

"""Local version"""

"""
A function cannot access a variable defined in another function.
"""

# def fun1():
#     x = 1
#     print(x)
# def fun2():
#     x = 2
#     print(x)

# fun1()
# fun2()


"""Enclosed version"""

# def fun1():
#     x = 1
#     def fun2():
#         print(x)
#     fun2()

# fun1()


"""Global version"""

# x = 3

# def fun1():
#     print(x)
# def fun2():
#     print(x)
# fun1()
# fun2()


"""Built-in version"""

from math import e

"""If we assign 'e = 3' outside of function, then the function will print 3 instead of the built-in value of e."""
# e = 3

def fun1():
    print(e)

fun1()