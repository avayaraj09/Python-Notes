# Python file detection

import os

"""
For a file path we can use:
Relative = folder/test.txt
Absolute = C:/Users/Avaya Raj/Desktop/test.txt
"""

"""To check directory comment this"""

file_path1 = "demo/test.txt"

"""To check file comment this"""

# file_path1 = "demo"

if os.path.exists(file_path1):
    print(f"The location '{file_path1}' exists.")

    if os.path.isfile(file_path1):
        print("That is a file")
    elif os.path.isdir(file_path1):
        print("That is a directory")
else:
    print("That location doesn't exist.")