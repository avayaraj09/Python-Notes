# Menu Program

menu = {"pizza": 300,
        "Mo-Mo": 150,
        "popcorn": 600,
        "fries": 250,
        "chips": 100,
        "Burger": 150,
        "soda": 100,
        "lemonade": 125}

cart = []
total = 0


print("---------- MENU ----------")
for key, value in menu.items():
        print(f"{key:10}: Rs {value:.2f}")
print("--------------------------")

while True:
        food = input("Select a food item (or q to Quit): ").lower()
        if food == "q":
                break
        elif menu.get(food) is not None:
                cart.append(food)

print("------- Your Order -------")

for food in cart:
        total += menu.get(food)
        print(food, end=", ")

print()
print(f"Total is: Rs {total:.2f}")
