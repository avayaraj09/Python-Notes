# Input = Function that is used to take data from user
#       Returns data as string

name = input("What is your name?:")
age = int(input("How old are you?:")) # Take age as input and convert to integer
# age = int(age)   if not converted in input then we can Convert age to integer like this

age += 1      # Increment age by 1  
# age = age + 1     We can also do like this

print(f"Hello {name}!")
print("Happy Birthday!")
print(f"You are {age} years old.")   