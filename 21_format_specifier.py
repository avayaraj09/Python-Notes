# format specifier formats a value based on what flags are used
# format specifier examples in Python

price1 = 3.1456
price2 = -9.123
price3 = 12.84
price4 = 345678.9999

print(f"Price1: {price1:.2f}")  # Formats to 2 decimal places

print(f"Price2: {price2:10}") # give spaces of 10 characters

print(f"Price3: {price3:010}") # pad with leading zeros to make it 10 characters

print(f"Price3: {price3:<10}") # give spaces of 10 characters and align left

print(f"Price3: {price3:>10}") # give spaces of 10 characters and align right

print(f"Price3: {price3:^10}") # give spaces of 10 characters and align center

print(f"Price2: {price2:+}") # show + sign for positive numbers
print(f"Price1: {price1:+}") # show + sign for positive numbers

print(f"Price2: {price2: }") # show space for positive numbers
print(f"Price1: {price1: }") # show space for positive numbers

print(f"Price4: {price4:+,.2f}") # show + sign and comma as thousand separator with 2 decimal places