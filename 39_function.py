# Function = A block of reusable code
#           place () after the fxn name to call it

"""Example 1"""
# def happy_birthday(name, age):
#     print(f"Happy Birthday to {name}!")
#     print(f"You are {age} years old")
#     print("Happy Birthday to you!")

# happy_birthday("Alice", 30)
# happy_birthday("Bob", 25)
# happy_birthday("Charlie", 40)

"""Example 2"""
# def display_invoice(username, amount, due_date):
#     print(f"Hello {username}")
#     print(f"Your bill of Rs. {amount:.2f} is due: {due_date}")

# display_invoice("Alice", 100.50, "2024-07-01")
# display_invoice("Bob", 250.75, "2024-07-15")
# display_invoice("Charlie", 500.00, "2024-08-01")


"""
return = statement used to end fxn
         and send a result back to the caller
"""

# def add(x, y):
#     z = x + y
#     return z

# def subtract(x, y):
#     z = x - y
#     return z

# def multiply(x, y):
#     z = x * y
#     return z

# def divide(x, y):
#     z = x / y
#     return z

# print(add(1, 2))        #becomes print(3)
# print(subtract(5, 3))   #becomes print(2)
# print(multiply(4, 6))   #becomes print(24)
# print(divide(10, 2))    #becomes print(5.0)

"""Example 2"""
# def create_name(first, last):
#     first = first.capitalize()
#     last = last.capitalize()
#     return first + " " + last

# full_name = create_name("spongebob", "squarepants")
# print(full_name)


"""
Recursion - defining something in terms of itself
"""


# def factorial(n):
#     if (n==0 or n==1):
#         return 1
#     else:
#         return n * factorial(n-1)

# print(factorial(5))
"""
print(factorial(5)) runs like this
5 * factorial(4)
5 * 4 * factorial(3)
5 * 4 * 3 * factorial(2)
5 * 4 * 3 * 2 * factorial(1)
5 * 4 * 3 * 2 * 1
"""


"""Fibonacci sequence"""
# f(0) = 0
# f(1) = 1
# f(2) = f(0) + f(1)
# f(n) = f(n - 1) + f(n - 2)

"""Print the value at that specific point"""
# def fibonacci(n):
#     if n < 0:
#         return "Enter a valid positive number"
#     elif n == 0:
#         return 0
#     elif n == 1:
#         return 1
#     else:
#         return fibonacci(n - 1) + fibonacci(n - 2)

# print(fibonacci(5))


"""Print the Fibonacci series"""

def fibonacci(n):
    if n < 0:
        return "Enter a valid positive number"
    elif n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

n = int(input("Enter the number of terms for Fibonacci Series: "))
for i in range(n):
        f_n = fibonacci(i)
        print(f_n, end=" ")


"""Memonization"""
# memo = {}

# def fibonacci(n):
#     if n in memo:
#         return memo[n]
#     elif n < 0:
#         return "Enter positive number"
#     elif n <= 1:
#         return n
#     else:
#         result = fibonacci(n-1) + fibonacci(n-2)
#         memo[n] = result
#         return result

# print(fibonacci(6))
# print(fibonacci(7))
# print(memo)