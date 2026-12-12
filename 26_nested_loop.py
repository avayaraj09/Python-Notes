# nested loop = a loop inside another loop
#           outer loop:
#                 inner loop:

for x in range(3):
    for y in range(1,10):
        print(y, end=" ")  # print numbers from 1 to 9 in same line # default end is \n (new line)
    print()  # print new line after inner loop is done