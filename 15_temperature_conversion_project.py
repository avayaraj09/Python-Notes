

unit = input("Is the temperature in Celsius or Fahrenheit? (C/F): ")
temp = float(input("Enter the temperature: "))

if unit == "C":
    c_temp = (temp * 9/5) + 32
    unit = "F"
    print(f"The temperature in Fahrenheit is: {round(c_temp, 2)} {unit}")
elif unit == "F":
    c_temp = (temp - 32) * 5/9
    unit = "C"
    print(f"The temperature in Celsius is: {round(c_temp, 2)} {unit}")
else:
    print("Invalid unit. Please enter 'C' for Celsius or 'F' for Fahrenheit.")