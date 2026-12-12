# conditional expression = A one-line shortcut for the if-else statement (ternary operator)
#                          Print or assign one of two values based on a condition
#                          X if condition else Y


"""Printing directly:"""

# num1 = 5
# num2 = -5

# print(f"{num1} is positive" if num1 >= 0 else f"{num1} is negative")
# print(f"{num2} is positive" if num2 >= 0 else f"{num2} is negative")

"""Assigning to a variable:"""

# num3 = int(input("Enter a number: "))

# result = "Even" if num3 % 2 == 0 else "Odd"
# print(f"The number {num3} is {result}.")

"""Another example:"""

# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))

# maximum = a if a > b else b
# minimum = b if a > b else a
# print(f"The maximum number between {a} and {b} is {maximum}.")
# print(f"The minimum number between {a} and {b} is {minimum}.")

"""Another one:"""

# age = int(input("Enter your age: "))

# status = "Adult" if age >= 18 else "Minor"
# print(f"You are an {status}.")

"""Another example:"""

# temp = float(input("Enter the temperature: "))

# weather = "Hot" if temp >= 20 else "Cold"
# print(f"The weather is {weather}.")

"""Final example:"""
# user_role = input("Enter your role (admin/user): ")

# access_level = "Full Access" if user_role == "admin" else "Limited Access"
# print(f"Your access level is: {access_level}.")