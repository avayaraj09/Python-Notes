#WAP to calculate area and perimeter of rectangle by taking length and width as input from user

length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))

area = length * width
perimeter = 2 * (length + width)

print(f"The area of the rectangle is: {area} cm²")
print(f"The perimeter of the rectangle is: {perimeter} cm")