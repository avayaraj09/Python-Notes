"""String Methods"""

# name = input("Enter your name: ")

# result = len(name)
# print(f"The length of your name is: {result}")

# result = name.find(" ")
# print(f"The index of the first space in your name is: {result}")

# result = name.rfind("a")
# print(f"The index of the last occurrence of 'a' in your name is: {result}")

# c_name = name.capitalize()
# print(f"Your name with the first letter capitalized: {c_name}")

# u_name = name.upper()
# print(f"Your name in uppercase: {u_name}")

# l_name = name.lower()
# print(f"Your name in lowercase: {l_name}")

# d_name = name.isdigit()
# print(f"Is your name made up of only digits? {d_name}")

# a_name = name.isalpha()
# print(f"Is your name made up of only alphabetic characters? {a_name}")

# an_name = name.isalnum()
# print(f"Is your name made up of only alphanumeric (A-Z,a-z,0-9) characters? {an_name}")

# il_name = name.islower()
# print(f"Is your name made up of lower characters? {il_name}")

# iu_name = name.isupper()
# print(f"Is your name made up of upper characters? {iu_name}")

# c_name = name.count("a")
# print(f"The number of times 'a' appears in your name: {c_name}")

# r_name = name.replace("a", "@")
# print(f"Your name with 'a' replaced by '@': {r_name}")


"""Some more"""

demo = "Demo !!! !!!\n"

# print(demo.rstrip("!"))     # removes trailing characters

# random = "Hello Bro"
# print(random.rsplit(" "))   # splits the string at specified instance and returns as list

# print(demo.center(20))      # alligns the string to the center as per the parameters

# print(demo.endswith("!!!")) # checks if the string ends with a given value
# print(demo.endswith("!!!", 3, 8))   # we can use it to check for a value in-between the string by providing start and end index

# print(demo.startswith("Demo"))

# print(demo.isprintable())   # checks if all values in string are printable or not   \n is present so False

# demo1 = "   "
# print(demo1.isspace())       # check if there is space or not

# demo3 = "Who Are You?"
# print(demo3.istitle())      # check if the first letter of string is capital or not

# print(demo.swapcase())         # change lower to upper and viceversa

demo4 = "His name is demo."
print(demo4.title())            # capitalize each letter of the word within string