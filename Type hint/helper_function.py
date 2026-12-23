"""Some helper function use in type hinting demo."""

custome_type_hint = dict[str, list[str]]  # mapping a str to a list of str

# ============= Some explanation and python features =================

# notice that in the custome data type, we are using the built in dict
# this feature was added in python 3.9
# Before, we need to use typing module and do somthing such as:
# from typing import Dict
# custome_type_hint = Dict[str, list[str]]
# By using built in, we save some extra import statement


def print_my_dict(dict_param: custome_type_hint) -> None:
    """Print content of a dictonary used in web."""
    for key, value in dict_param.items():
        print(f"NAME:{key}")
        print(f"IP:{value[0]}")
        print(f"Porte:{value[1]}")
        print(f"Active:{value[1]}")
