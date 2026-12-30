# if = Do something if a condition is true
# else = Do something else


"""Example 1"""

# age = int(input("Enter your age: "))

# if age > 100:
#     print("You are very old!")
# elif age >= 18:
#     print("You are an adult.")
# elif age < 0:
#     print("You havent been born yet.")
# else:
#     print("You are a minor.")


"""Example 2"""

# response = input("Would you like dessert? (Y/N): ")

# if response == "Y":
#     print("Here is your dessert!")
# else:
#     print("No dessert for you.")


"""Example 3"""

# name = input("Enter your name: ")

# if name == "":
#     print("You did not enter your name.")
# else:
#     print(f"Hello {name}!")


"""Example 4  Using Booleans with IF else statements"""

# for_sale = True

# if for_sale:
#     print("This item is for sale.")
# else:
#     print("This item is not for sale.")


"""Example 5  Using Booleans with IF else statements"""   

# online = False
# if online:
#     print("You are online.")
# else:
#     print("You are offline.")


"""Example 6 Nested If Else"""

# num = int(input("Enter a number: "))
# if num < 0:
#     print("Your number is negative")
# elif num > 0:
#     if num <= 10:
#         print("Your number is between 1 and 10.")
#     elif num > 10 and num <=20:
#         print("Your number is between 11 and 20.")
#     else:
#         print("Your number is greater than 20.")
# else:
#     print("Your number is zero.")


"""Greeting program based on time"""
name = input("Enter your name: ")
import time
t = time.strftime('%H:%M:%S')
hour = int(time.strftime("%H"))

if 0 <= hour < 12:
    print(f"Good Morning! {name}")
elif 12 <= hour < 17:
    print(f"Good Afternoon! {name}")
else:
    print(f"Good Night! {name}")

print(f"Current Time is {t}")