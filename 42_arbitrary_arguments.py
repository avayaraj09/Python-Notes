# *args = allows you to pass multiple non-key arguments
# **kwargs = allows you to pass multiple keyword-arguments
#             * unpacking operator


# def add(*args):
#     total = 0
#     for arg in args:
#         total += arg
#     return total

# print(add(1, 2, 3))


# def display_name(*args):
#     for arg in args:
#         print(arg, end=" ")

# display_name("Naruto", "Uzumaki", "Sasuke", "Uchiha", "Sakura", "Haruno")


# def print_address(**kwargs):
#     for key,value in kwargs.items():
#         print(f"{key}: {value}")

# print_address(street="123 Fake St.", apartment="4B", city="Doomsworld", state="NPL", zip="62704")


def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()

    if "apartment" in kwargs:
        print(f"{kwargs.get('street')} {kwargs.get('apartment')}")
    elif "pobox" in kwargs:
        print(f"{kwargs.get('street')}")
        print(f"{kwargs.get('pobox')}")
    else:
        print(f"{kwargs.get('street')}")
    print(f"{kwargs.get('city')} {kwargs.get('state')}, {kwargs.get('zip')}")
    
shipping_label("Naruto", "Uzumaki", 
                street="123 Fake St.",
                apartment="4B",
                # pobox="PO Box 123",      # Toggle apartment and pobox
                city="Doomsworld",
                state="NPL",
                zip="62704")