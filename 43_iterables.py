# Iterables = An object/collection that can return its elements one at a time,
#             allowing it to be iterated over in a loop

# numbers = [1, 2, 3, 4, 5]
# # for number in numbers:
# for number in reversed(numbers):
#     print(number)


"""Set"""
# fruits = {"apple", "banana", "cherry"}

# for fruit in fruits:
#     print(fruit)


"""String"""
# name = "Naruto Uzumaki"
# for letter in name:
#     print(letter)

"""Dictionary"""
student = {"name": "Spongebob", 
            "age": 25,
            "grade": "A"}

for key in student:
    print(key)  # prints the keys   

for value in student.values():
    print(value)  # prints the values

for key, value in student.items():
    print(f"{key}: {value}")  # prints the keys and values
