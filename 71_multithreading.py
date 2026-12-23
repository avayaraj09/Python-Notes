# multithreading = Used to perform multiple tasks concurrently (multitasking)
#                  Good for I/O bound tasks like reading files or fetching data from APIs
#                  threading.Thread(target=my_function)

import threading
import time

def walk_dog(name, l_name):
    time.sleep(8)
    print(f"You finish walking {name} {l_name}.")

def take_out_trash():
    time.sleep(2)
    print("You take out the trash.")

def get_mail():
    time.sleep(4)
    print("You get the mail.")


"""Slower does task one by one"""

# walk_dog()
# take_out_trash()
# get_mail()

task1 = threading.Thread(target=walk_dog, args=("Scooby", "Doo"))
task1.start()

task2 = threading.Thread(target=take_out_trash)
task2.start()

task3 = threading.Thread(target=get_mail)
task3.start()

task1.join()
task2.join()
task3.join()

print("All Task are complete!")