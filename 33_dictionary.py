# dictionary = collection of {key: value} pairs ordered, changable, indexed. No duplicate members

capitals = {"Nepal": "Kathmandu",
            "USA": "Washington D.C.",
            "India": "New Delhi",
            "China": "Beijing"}

# print(dir(capitals))    # print different attributes that can be used
# print(help(capitals))   # print description of each attributes

# print(capitals["USA"]) # returns the value assosated with key if key is absent then throws error
# print(capitals.get("USA")) # returns the value assosated with key
# print(capitals.get("Japan")) # returns the value "None"

# "Checking if key is present or not"
# if capitals.get("USA"):
#     print("This Capital exists.")
# else:
#     print("This Capital doesnot exist.")

"Add or Update new pair in dictionary"

# capitals.update({"Germany": "Berlin"})
# capitals.update({"USA": "Detroit"})

"To remove a pair"
# capitals.pop("China")

"To remove latest value"
# capitals.popitem()

# capitals.clear()    # This will clear the dictionary

# keys = capitals.keys()    # get all keys of dictionary
# print(keys)

# for key in capitals.keys():
#     print(key)

# values = capitals.values()  # get all values of dictionary
# print(values)

# for value in capitals.values():
#     print(value)

# items = capitals.items()  # get all items in tuples list
# print(items)

# for key, value in capitals.items():
#     print(f"{key}: {value}")

print(capitals)
