"""Goal: introduce type hinting feature.

Python is dynamic language --> we don't need to specify type when decalring
variables

But we can use type hint

Purpose of type hint: make code more readable to other developers

In this script: we explore type hint with variables and data strucure

A nice tool to verify type checking is mypy
    Beaware it only verify that the type is correct, but if we
    are using the function in a logical way (or correct way)
"""
from helper_function import print_my_dict  # importing custome function

# Part 1: type hint with variables

my_str_1 = "Hello"  # no type hint

my_str_2: str = "Hello typehint"  # with type hint

# with data structure (list,dictionary)
my_dict: dict[int, str] = {1: "Ranim", 2: "Sam"}

my_list: list[float] = [2.3, 4, 3.2]
# when use type hint with list, we cant define mixed data types anymore

# the type hinting is called variable annotation

# ==========================================================================

# Part 2: custome type hint: see helper_function.py module

# we can define a custome type (a more complicated one)

my_custome_dict = {"Main Server": ["1.1.1", "80", "yes"],
                   "Server #2": ["1.1.2", "81", "no"]}

# this is a function using type hinting in its signature
print_my_dict(my_custome_dict)



















