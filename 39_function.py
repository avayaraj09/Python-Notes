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
def create_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last

full_name = create_name("spongebob", "squarepants")
print(full_name)
