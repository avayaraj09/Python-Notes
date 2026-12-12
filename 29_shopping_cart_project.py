# Shopping Cart Program

foods = []
prices = []
total = 0

while True:
    food = input("Enter a food item (or q to quit): ")
    if food.lower() == "q":
        break
    else:
        price = float(input(f"Enter the price of {food}: "))
        foods.append(food)
        prices.append(price)

print("----- Your Shopping Cart -----")

for food in foods:
    print(food, end=" ")

for price in prices:
    total += price

print()
print(f"Your total is: ${total:.2f}")