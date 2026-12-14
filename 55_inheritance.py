# Inheritance = Allows a class to inherit ttributrs and methods from another class
#               Helps with code reusability and extensibility
#               class Child(Parent)

class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")

class Dog(Animal):
    def speak(self):
        print("Woof!")

class Cat(Animal):
    def speak(self):
        print("Meow!")

class Mouse(Animal):
    def speak(self):
        print("Squeek!")

dog = Dog("Scooby")
cat = Cat("Tom")
mouse = Mouse("Jerry")


"""Example of child accesing parent"""

# print(mouse.name)
# print(mouse.is_alive)
# dog.eat()
# cat.sleep()

"""Example of child accessing own"""

dog.speak()
cat.speak()
mouse.speak()