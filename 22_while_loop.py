"""while loop = execute a block of code while some condition is true"""

# name = input("Enter your name: ")

# # if name == "":
# #     print("You did not enter your name. Please try again.")
# # else:
# #     print(f"Hello {name}!")

# """To continiuously check if the name is empty and prompt user to enter name again until they enter a valid name, we can use while loop."""

# # while name == "":
# #     print("You did not enter your name. Please try again.") 
# # print(f"Hello {name}!")

# """We need some way to break out of infinite loop else it will continue forever like in upper example.
# So we can ask for input again inside the loop to give user chance to enter valid name."""

# while name == "":
#     print("You did not enter your name. Please try again.")
#     name = input("Enter your name: ")
# print(f"Hello {name}!")

"""Another example"""

# age = int(input("Enter your age: "))

# while age < 0:
#     print("Age cannot be negative. Please enter a valid age.")
#     age = int(input("Enter your age: "))
# print(f"You are {age} years old.")

"""Another example"""

# food = input("Enter the food you like (q to quit): ")

# while food != "q":          # while not food == "q"
#   while food == "":
#     print("Kindly enter the name.")
#     food = input("Enter the food you like (q to quit): ")
#   print(f"You like {food}.")
#   food = input("Enter the food you like (q to quit): ")
# print("Good Bye!")


"""Another example"""

num = int(input("Enter a number from 1 to 10: "))

while num < 1 or num > 10:
    print("Invalid number. Please try again.")
    num = int(input("Enter a number from 1 to 10: "))
print(f"Your number is {num}")