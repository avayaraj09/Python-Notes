# Membership operators = used to test whether a value or variable is found in a sequence
#                         (string, list, tuple, set and dictionary)
#                         1. in
#                         2. not in

"""01"""

# word = "PYTHON"
# letter = input("Guess a letter in the word: ").upper()

# if letter in word:
#     print(f"There is a {letter}")
# else:
#     print(f"{letter} is not in the word")

"""02"""

# secret_word = "APPLE"
# letter = input("Guess a letter in the word: ").upper()

# if letter not in secret_word:
#     print(f"{letter} is not in the word")
# else:
#     print(f"There is a {letter}")

"""03"""

# students = {"Naruto", "Sasuke", "Sakura"}
# student = input("Enter the name of a student: ")

# if student in students:
#     print(f"{student} is a student")
# else:
#     print(f"{student} was not found")

"""04"""

# grades = {"Naruto": 90, "Sasuke": 85, "Sakura": 95}
# student = input("Enter the name of a student: ")

# if student in grades:
#     print(f"{student}'s grade is {grades[student]}")
# else:
#     print(f"{student} was not found")

"""05"""

email = input("Enter your email: ")

if "@" in email and "." in email:
    print("Valid email")
else:
    print("Invalid email")