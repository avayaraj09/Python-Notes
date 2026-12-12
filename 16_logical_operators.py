# logical operators - evaluate multiple conditions (or, and, not)
#                and- at least one condition must be True
#                 or- both conditions must be True
#                not- inverts the condition (not False, not True)

# Example 1  using "and"

age = int(input("Enter your age: "))

if age >= 18 and age <= 65:
    print("You are an adult and of working age.")
else:
    print("You are either a minor or retired.")

# Example 2  using "or"

number = int(input("Enter a number: "))

if number < 0 or number > 100:
    print("The number is out of range.")
else:
    print("The number is within range.")

# Example 3  using "not"

is_raining = input("Is it raining? (yes/no): ")

if not is_raining == "yes":
    print("You don't need an umbrella.")
else:
    print("You should take an umbrella.")