# keyword arguments = an argument preceded by an identifier
#                     helps with readability
#                     order of arguments does not matter


# def hello(greeting, title, first, last):
#     print(f"{greeting} {title} {first} {last}")

# hello(first="Naruto", title="Mr.", greeting="Hello", last="Uzumaki")


# for x in range(1, 11):
#     print(x, end=" ")


# print("1", "2", "3", "4", "5", sep="-", end=" ")

"""   Exercise   """

def get_phone(country, area, first, last):
    return f"{country}-{area}-{first}-{last}"

print(get_phone(country="977", area="984", first="456", last="7890"))
