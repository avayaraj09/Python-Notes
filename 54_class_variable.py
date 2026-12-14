# class variable = Shared among all instances of a class
#                  Defined outside the constructor
#                  Allow you to share data among all objects created from that class

class Student:

    class_year = 2026                   #Class variable
    num_students = 0

    def __init__(self, name, age):
        self.name = name                #Instance variable
        self.age = age                  #Self refers to the object we are currently working
        Student.num_students += 1       # To modify class variable use class name

student1 = Student("Spongebob", 30)
student2 = Student("Patric", 35)
student3 = Student("Sandy", 27)
student4 = Student("Squidward", 33)

# print(student1.name)
# print(student1.age)
# print(Student.class_year)

# print(student2.name)
# print(student2.age)
# print(Student.class_year) # Its good to access class variable of class we can access it from object also.

# print(Student.num_students)

print(f"My graduating class of {Student.class_year} has {Student.num_students} students.")
print(student1.name)
print(student2.name)
print(student3.name)
print(student4.name)