"""For loop = execute a block of code a specific number of times"""


# name = "Demo"
# for i in name:
#     print(i)

# colors = ["Red", "Green", "Yellow"]
# for color in colors:
#     print(color)
#     for i in color:
#         print(i)


"""Example 1: Print numbers from 1 to 10"""

# for counter in range(1, 11):   # range(start, stop)  # stops at 10  # counter can be named anything
#     print(counter)


"""Example 2: Print numbers backwards from 10 to 1"""

# for x in reversed(range(1, 11)):   # counting backwards
#     print(x)

# print("Happy New Year!")

"""Example 3: Print numbers from 1 to 10 with step of 2"""

# for x in range(1, 11, 2):   # range(start, stop, step)  # stops at 10  # counter can be named anything
#     print(x)

"""Example 4"""

# credit_card = "1234-5678-9101-1121"

# for x in credit_card:   # iterate through each character in the string
#     print(x)


"""Example 5"""

# for x in range(1,11):
#     if x == 5:
#         print("Skipping 5")
#         # break         # if used break, it will exit the loop
#         continue   # skip the rest of the code in the loop and move to the next iteration   
#     else:
#         print(x)


"""

Using else with loops

"""

# for i in range(6):
#     print(i)
#     # if i == 4:    
#     #     break     # break will close the loop completely
# else:
#     print("No i")


for x in range(5):
    print("iteration no {} in forloop".format(x+1) )
else:
    print("else block in loop" )
print("Out of loop" )


# i = 0
# while i < 7:
#     print(i)
#     i += 1
#     if i == 4:
#         break
# else:
#     print("No i")

# print("Out of the loop.")