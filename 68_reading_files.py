# Python reading files (.txt, .json, .csv)

"""Example 1"""

# file_path = "output.txt"

# try:
#     with open(file_path, "r") as file:
#         content = file.read()
#         print(content)
# except FileNotFoundError:
#     print("That file was not found.")
# except PermissionError:
#     print("You do not have permission to read that file.")



"""Example 2"""

# import json

# file_path = "output.json"

# try:
#     with open(file_path, "r") as file:
#         content = json.load(file)
#         print(content["name"])
#         print(content["age"])
#         print(content["job"])
# except FileNotFoundError:
#     print("That file was not found.")
# except PermissionError:
#     print("You do not have permission to read that file.")



"""Example 3 - csv file"""

import csv

file_path = "output.csv"

try:
    with open(file_path, "r") as file:
        content = csv.reader(file)
        for line in content:
            print(line)
            # print(line[0])  # Using index to access specific column data
except FileNotFoundError:
    print("That file was not found.")
except PermissionError:
    print("You do not have permission to read that file.")