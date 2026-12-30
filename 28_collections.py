# collections = single variable that holds multiple values
# list = [] ordered and changable. Allows duplicate members
# tuple = () ordered and unchangable. Allows duplicate members faster
# set = {} unordered and immutable. No duplicate members. but we can add or remove items
# dictionary = {key: value} unordered, changable, indexed. No duplicate members in 33.py


"""list example"""

# fruits = ["apple", "banana", "orange", "mango"]


"""accessing items in list"""

# print(fruits[0])  # access first item
# print(fruits[-1])  # access last item
# print(fruits[1:4])  # access items from index 1 to 3
# print(fruits[:4])  # access items from index 0 to 3
# print(fruits[::2])  # access items from start to end with step of 2
# print(fruits[::-1])  # access items in reverse order

"""loop through the list"""

# for fruit in fruits:
#     print(fruit)

"""list methods"""

# print(dir(fruits))  # shows all the methods available for list object
# print(help(fruits))  # shows how to use list object and its methods

# print(len(fruits))      # get length of the list
# print("apple" in fruits)  # check if item exists in the list
# fruits[0] = "kiwi"  # change item value
# fruits.append("grape")  # add item to the end of the list
# fruits.remove("banana")  # remove item from the list
# fruits.insert(1, "strawberry")  # insert item at specific index
# fruits.sort()  # sort the list in ascending order
# fruits.sort(reverse=True)  # sort the list in descending order
# fruits.reverse()  # reverse the order of the list
# fruits.clear()  # remove all items from the list
# print(fruits.index("orange"))  # get index of an item
# print(fruits.count("apple"))  # count occurrences of an item

# m = fruits.copy()
# m[0] = 0
# print(m)

# a = [1, 12, 3, 5, 2, 6]
# b = [90, 100, 110]
# # a.extend(b)
# # print(a)

# k = a + b
# print(k)

# print(fruits)


"""Set example"""

# fruits = {"apple", "banana", "orange", "mango", "apple"}  # duplicate "apple" will be ignored

# print(len(fruits))      # get length of the set
# print("apple" in fruits)  # check if item exists in the set

# fruits.add("grape")  # add item to the set
# fruits.remove("banana")  # remove item from the set if item isn't in set it raise error
# fruits.discard("banana")  # remove item from the set if item isn't in set doesnt raise error
# fruits.pop()  # remove a random item from the set
# del.fruits  # delete the set
# fruits.clear()  # remove all items from the set


# print(fruits)  # sets are unordered, so the order of items may vary


s1 = {1,2,5,6}
s2 = {3,6,7}
s3 = {2,5}

# print(s1.union(s2))

# s1.update(s2)
# print(s1, s2)

# print(s1.intersection(s2))

# print(s1.difference(s2))

# print(s1.isdisjoint(s2))

# print(s1.issuperset(s2))
# print(s1.issuperset(s3))

print(s3.issubset(s1))

"""Tuple example"""

fruits = ("apple", "banana", "orange", "mango", "apple")  # duplicate "apple" is allowed

# print(len(fruits))      # get length of the tuple
# print("apple" in fruits)  # check if item exists in the tuple

# print(fruits.index("orange"))  # get index of an item
# print(fruits.count("apple"))  # count occurrences of an item


"""loop through the Tuple"""

# for fruit in fruits:
#     print(fruit)

"""If we need to change tuple then we can do like this"""

# countries = ("Spain", "Italy", "India", "England", "Germany")
# temp = list(countries)
# temp.append("Russia")
# temp.pop(3)
# temp[2] = "Finland"
# countries = tuple(temp)
# print(countries)

"""We cant change the tuple but we can concat and store in new tuple"""