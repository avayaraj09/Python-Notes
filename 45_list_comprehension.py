# List Comprehension = A concise way to create lists in Python
#                     Compact and easier to read than traditional loops
#                     [expression for value in iterable if condition]


"""Traditional way"""

# doubles = []
# for x in range(1, 11):
#     doubles.append(x * 2)
# print(doubles)


"""List comprehension way"""

# doubles = [x * 2 for x in range(1, 11)]
# print(f"Doubles: {doubles}")

# triples = [y * 3 for y in range(1, 11)]
# print(f"Triples: {triples}")

# squares = [z * z for z in range(1, 11)]
# print(f"Squares: {squares}")

"""02"""

# fruits = ["apple", "banana", "cherry", "mango"]
# fruits_upper = [fruit.upper() for fruit in fruits]
# print(f"Uppercase fruits: {fruits_upper}")

# fruits_char = [fruit[0] for fruit in fruits]
# print(f"First character of fruits: {fruits_char}")

"""List comprehension with condition"""

# numbers = [1, 2, -3, 4, -5, 6, -7, 8, 9, -10]

# positive_numbers = [num for num in numbers if num >= 0]
# print(f"Positive numbers: {positive_numbers}")

# negative_numbers = [num for num in numbers if num < 0]
# print(f"Negative numbers: {negative_numbers}")

# even_numbers = [num for num in numbers if num % 2 == 0]
# print(f"Even numbers: {even_numbers}")

# odd_numbers = [num for num in numbers if num % 2 != 0]
# print(f"Odd numbers: {odd_numbers}")

"""Next Example"""

grades = [80, 75, 45, 55, 70, 90, 65]
passing_grades = [grade for grade in grades if grade >= 60]
print(f"Passing grades: {passing_grades}")