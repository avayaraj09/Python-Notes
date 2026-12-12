# Python weight converter project

weight = float(input("Enter the weight: "))
unit = input("Is the weight in Kilogram or Gram? (K/G): ")

if unit == "K":
    c_weight = weight * 1000
    unit = "G"
    print(f"The weight in Grams is: {round(c_weight)} {unit}")
elif unit == "G":
    c_weight = weight / 1000
    unit = "Kg"
    print(f"The weight in Kilograms is: {round(c_weight)} {unit}")
else:
    print("Invalid unit. Please enter 'K' for Kilogram or 'G' for Gram.")