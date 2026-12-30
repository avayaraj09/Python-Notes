# exception = An event that interrupts the flow of a program
#             (ZeroDivisionError, TypeError, ValueError)
#             1. try, 2. except, 3. finally


"""Example 1"""

# try:
#     number = int(input("Enter a number: "))
#     print(f"Multlipication Table of {number} is: ")

#     for i in range(1, 11):
#         print(f"{number} X {i} = {number*i}")
# except:
#     print("Input Error!!!")


"""Example 2"""

try:
    num = int(input("Enter an integer: "))
    a = [6, 3]
    print(f"The value at index {num} is {a[num]}.")
except ValueError:
    print("Number entered is not an integer.")
except IndexError:
    print("Index Error!")



# try:
#     number = int(input("Enter a number: "))
#     print(1/number)
# except ZeroDivisionError:
#     print("You can't divide by zero IDIOT!")
# except ValueError:
#     print("Enter only numbers please!")
# except Exception:
#     print("Something went wrong!")
# finally:
#     print("Do some cleanup here")