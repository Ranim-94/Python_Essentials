"""In this demo, we try to implement a multiple command parser.

List of resources I used:
        - https://docs.python.org/3/library/argparse.html#sub-commands
            official documentation, sub-commands part
        - https://realpython.com/command-line-interfaces-python-argparse/#adding-subcommands-to-your-clis
        - https://gist.github.com/amarao/36327a6f77b86b90c2bca72ba03c9d3a
            (handling multiple subparser)
"""

import argparse
from helper_functions import compute_cube, compute_square

# step 1: instantiate a parser object
global_parser = argparse.ArgumentParser(prog="calc")

# from the globa parser, we add subparser which will hold different command
subparsers = global_parser.add_subparsers(title="subcommands", dest='command',
                                          help="arithmetic operations")
# dest='command' is necessary so we can use it with parse_args()

# add parser for the command sq (as if square) (the 1st taks we want to do)
add_parser = subparsers.add_parser("sq", help="a**2")  # this the command part
add_parser.add_argument('nb', help='a real nb to compute its square value',
                        type=float)
add_parser.set_defaults(func=compute_square)

# add parser for the command cb (as if cube) (the 2nd taks)
sub_parser = subparsers.add_parser("cb", help="a**3")
sub_parser.add_argument('nb', help='a real nb to compute its cube value',
                        type=float)
sub_parser.set_defaults(func=compute_cube)

# parsing variables intor the namspace
# notice that parse_args() can only be used with the global parser,
# and nto the subparser part
args = global_parser.parse_args()

# testing wich task has beed done
if args.command == 'sq':
    print('operation choice: square \n')

elif args.command == 'cb':
    print('operation choice: cube \n')

# printing result in the terminal
print(f'result = {args.func(args)}')
