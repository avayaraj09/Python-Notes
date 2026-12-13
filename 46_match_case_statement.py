# Match-case Statement (switch) = An alternative to using many 'elif' statements
#                                 Execute a block of code if the value matches a 'case'
#                                 Benefits: Cleaner and easier to read

"""Without match-case statement"""

# def day_of_week(day):
#     if day == 1:
#         return "It is Sunday"
#     elif day ==2:
#         return "It is Monday"
#     elif day == 3:
#         return "It is Tuesday"
#     elif day == 4:
#         return "It is Wednesday"
#     elif day == 5:
#         return "It is Thursday"
#     elif day == 6:
#         return "It is Friday"
#     elif day == 7:
#         return "It is Saturday"
#     else:
#         return "Invalid day"

# day = int(input("Enter a day (1-7): "))
# print(day_of_week(day))


"""With match-case statement"""

# def day_of_week(day):
#     match day:
#         case 1:
#             return "It is Sunday"
#         case 2:
#             return "It is Monday"
#         case 3:
#             return "It is Tuesday"
#         case 4:
#             return "It is Wednesday"
#         case 5:
#             return "It is Thursday"
#         case 6:
#             return "It is Friday"
#         case 7:
#             return "It is Saturday"
#         case _:
#             return "Invalid day"

# day = int(input("Enter a day (1-7): "))
# print(day_of_week(day))

"""Next Example"""

def is_weekend(day):
    match day:
        case "Saturday" | "Sunday":        #Dont forget to use the | operator to combine multiple cases
            return True
        case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":    #Dont need this case but it is good to have it for clarity
            return False
        case _:
            return False

day = input("Enter a day: ")
print(f"Is {day} a weekend? {is_weekend(day)}")