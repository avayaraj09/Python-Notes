# Shopping expense calculator

item = input("What item did you buy?: ")
price = float(input("What is the price?: "))
quantity = int(input("How many would you like?: "))

total = price * quantity

print(f"You bought {quantity} {item}/s at Rs {price} each.")
print(f"Your total is: Rs {total}")