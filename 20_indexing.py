# indexing = accessing elements of a sequence using [ ] (indexing operator)
#            [start:stop:step] (slicing operator)


"""Example:"""

fruit = "Mango"
print(fruit[-4:-2])

credit_card_number = "1234 5678 9012 3456"

# first_digit = credit_card_number[0]
# print(f"The first digit of the credit card number is: {first_digit}")

# last_digit = credit_card_number[-1]
# print(f"The last digit of the credit card number is: {last_digit}")

# first_four_digits = credit_card_number[0:4]
# print(f"The first four digits of the credit card number are: {first_four_digits}")

# middle_digits = credit_card_number[5:9]
# print(f"The middle digits of the credit card number are: {middle_digits}")

# last_four_digits = credit_card_number[-4:]
# print(f"The last four digits of the credit card number are: {last_four_digits}")

# every_second_digit = credit_card_number[::2]    # Dont need to write 0 for start and end if you want everything
# print(f"Every second digit of the credit card number is: {every_second_digit}")

# reversed_number = credit_card_number[::-1]
# print(f"The credit card number in reverse is: {reversed_number}")

last_four_number = credit_card_number[-4:]
print(f"**** **** **** {last_four_number}")