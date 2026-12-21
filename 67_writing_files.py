# Python writing files (.txt, .json, .csv)

"""
with is a statement used to wrap a block of code here if we open a file it will close a file automatically
open(file, mode)
w = Creates a file if it doesn't exist else overwrites its contents
x = creates a file if file doesn't exist else shows error
a = Creates a file if it doesn't exist else adds content at the end
r = Opens an existing file for reading else shows error
"""



"""Example - 01"""

# txt_data = "I like Mo-Mo."

# file_path = "output.txt"

# # with open(file_path, "w") as file:
# #     file.write(txt_data)
# #     print(f"txt file '{file_path}' was created.")

# # try:
# #     with open(file_path, "x") as file:
# #         file.write(txt_data)
# #         print(f"txt file '{file_path}' was created.")
# # except FileExistsError:
# #     print("That file already exists!")

# with open(file_path, "a") as file:
#     file.write("\n" + txt_data)
#     print(f"txt file '{file_path}' was created.")



"""Example - 02 - Collection"""

# employees = ["Ram", "Hari", "Shyam", "Sita"]

# file_path = "output.txt"

# try:
#     with open(file_path, "w") as file:
#         for employee in employees:
#             file.write(employee + "\n")
#         print(f"txt file '{file_path}' was created.")
# except FileExistsError:
#     print("That file already exists!")



"""Example - 03 json file"""

# import json

# employee = {
#     "name": "Spongebob",
#     "age": 30,
#     "job": "cook"
# }

# file_path = "output.json"

# try:
#     with open(file_path, "w") as file:
#         json.dump(employee, file, indent=4)
#         print(f"json file '{file_path}' was created.")
# except FileExistsError:
#     print("That file already exists!")



"""Example - 04 csv file"""

import json
import csv

employees = [["Name", "Age", "Job"],
             ["Ram", 20, "Cook"],
             ["Hari", 30, "Pilot"],
             ["Sita", 25, "Nurse"]]

file_path = "output.csv"

try:
    # with open(file_path, "w") as file: #default value
    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)
        print(f"csv file '{file_path}' was created.")
except FileExistsError:
    print("That file already exists!")
