import time

# my_time = int(input("Enter the time in seconds for the countdown timer: "))

# for x in range(my_time, 0, -1):
#     print(x)
#     time.sleep(1)   # pause the program for 1 second

# print("Time's up!")


my_time = int(input("Enter the time in seconds for the countdown timer: "))

for x in range(my_time, 0, -1):

    seconds = x % 60
    minutes = int((x / 60) % 60)
    hours = int(x / 3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")  # \r moves the cursor back to the beginning of the line
    time.sleep(1)

print("Time's up!")
