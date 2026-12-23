
from Classes_Functions.function_file import square_nb

from argparse import ArgumentParser


"""
Some explanation of the argparser:

    - it is a way to get input parameters when we have a script which need to
    work on other computers
        - it is similar on how Linux program work when running them

    - After import argparser (the steps):
            - we need to instantiate
            - then provide some input argument
            - we import the input arguemtns into the scope of the
            program so we can use them

    - To run the script from the command line, type:
        python3 file_name.py input(the one we need to enter)
"""


# Demo 1: Write a function which accept some number and square it

# Note: see Main_function_square_classical.py to compare arparser
# with the classical way of getting input


# Step 1: instantiate
parser = ArgumentParser()

# Step 2: providing the argument
parser.add_argument("some_nb", type=float)

"""
Note: if we want to add extra input, we use also add_argument:

    parser.add_argument('some_2nd_nb', type = float)

"""


# Step 3: adding the argument into the variable name space args so
# we can use them later in the program
args = parser.parse_args()

# call the function
result = square_nb(args.some_nb)

print(f"Argparser demo: result for input = {args.some_nb} is : {result}")
