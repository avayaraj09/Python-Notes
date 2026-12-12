name = input("Enter your name: ")

result = len(name)
print(f"The length of your name is: {result}")

result = name.find(" ")
print(f"The index of the first space in your name is: {result}")

result = name.rfind("a")
print(f"The index of the last occurrence of 'a' in your name is: {result}")

c_name = name.capitalize()
print(f"Your name with the first letter capitalized: {c_name}")

u_name = name.upper()
print(f"Your name in uppercase: {u_name}")

l_name = name.lower()
print(f"Your name in lowercase: {l_name}")

d_name = name.isdigit()
print(f"Is your name made up of only digits? {d_name}")

a_name = name.isalpha()
print(f"Is your name made up of only alphabetic characters? {a_name}")

c_name = name.count("a")
print(f"The number of times 'a' appears in your name: {c_name}")

r_name = name.replace("a", "@")
print(f"Your name with 'a' replaced by '@': {r_name}")

