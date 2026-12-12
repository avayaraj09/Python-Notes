# We use it to convert a variable from one data type into another
#   str(), int(), float(), bool()

name = "Demo"
age = 25
gpa = 3.5
is_student = True

print(type(name))
print(type(age))
print(type(gpa))
print(type(is_student))

gpa = int(gpa)
print(gpa)

# age = float(age)
# print(age)

age = str(age)

age += "1"

# print(type(age))
print(age)

name = bool(name)
print(name)     #Displays True even if there is single character i.e "A..Z" else i.e " " display False