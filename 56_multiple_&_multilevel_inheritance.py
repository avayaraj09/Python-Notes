# multiple inheritance = inherit from more than one parent class
#                        C(A, B)

# multilevel inheritance = inherit from a parent which inherits from another parent
#                          C(B) <- B(A) <- A


""" Example of multiple inheritance """

# class Prey:
#     def flee(self):
#         print("This animal is fleeing")

# class Predator:
#     def hunt(self):
#         print("This animal is hunting")

# class Rabit(Prey):
#     pass

# class Hawk(Predator):
#     pass

# class Fish(Prey, Predator):
#     pass

# rabbit = Rabit()
# hawk = Hawk()
# fish = Fish()

# rabbit.flee()     # rabbit.hunt() wont work
# hawk.hunt()       #hawk.flee() wont work

# fish.flee()
# fish.hunt()


""" Example of multilevel inheritance """

class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

class Prey(Animal):
    def flee(self):
        print(f"{self.name} is fleeing")

class Predator(Animal):
    def hunt(self):
        print(f"{self.name} is hunting")

class Rabit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass

rabbit = Rabit("Rio")
hawk = Hawk("Tony")
fish = Fish("Nemo")

rabbit.eat()
hawk.sleep()
fish.eat()