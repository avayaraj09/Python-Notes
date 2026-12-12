import random

# number = random.randint(1, 10)        #to get whole number

low = 1
high = 100
# number = random.randint(low, high)
number = random.random()            #to get floating-point number  

print(number)


"""Choice"""
options = ("rock", "paper", "scissors")
choice = random.choice(options)

print(choice)

"""Shuffle"""
cards = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
random.shuffle(cards)
print(cards)