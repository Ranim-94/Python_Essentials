"""
Description:

A simple script in order to compare it with
argparser way to get some inputs

"""

from Classes_Functions.function_file import square_nb

# the classical way: change number in the IDE
some_nb = 4

# call the function
result = square_nb(some_nb)

# print the result
print(f"Result for input = {some_nb} = {result}")
