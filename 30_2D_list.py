fruits = ["apple", "banana", "orange", "mango"]
vegetables = ["carrot", "broccoli", "spinach"]
meats = ["chicken", "beef", "pork"]

groceries = [fruits, vegetables, meats]  # create a 2D list 
"""You dont need names of list simply you can do it by doing 
groceries = [["apple", "banana", "orange", "mango"], ["carrot", "broccoli", "spinach"], ["chicken", "beef", "pork"]]"""

# print(groceries[0])  # access the first list (fruits)
# print(groceries[1])  # access the second list (vegetables)
# print(groceries[2])  # access the third list (meats)

# print(groceries[0][0])  # access the first item in the first list (apple)
# print(groceries[1][0])  # access the first item in the second list (carrot)
# print(groceries[2][2])  # access the third item in the third list (pork)

"""loop through the 2D list to print all items"""

for category in groceries:  # loop through each category (fruits, vegetables, meats)
    for food in category:  # loop through each item in the category
        print(food, end=" ")  # print the food item with a space separator
    print()  # print a new line after each category