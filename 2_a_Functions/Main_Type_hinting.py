



from Classes_Functions.function_file_example import \
perimeter_area_rect

# Type hinting for function 

# 1: basic syntax of type hinting

var_1:int = 5
'''
Syntax: name of the variable: type = some value
'''
print(f'--> Printing variable value: {var_1} \n')

# =========== Trying for other data types ==========

# for list for example
mylist_1:list[int]  = [1,32,34]
'''
If we do type hinting in a list, we can't create 
a list of multiple value
'''

# for dictionary: the key is string and value is int
my_dict:dict[str,int] = {'key_1':1,'key_2':3}

# for a set
my_set:set[int] = {1,2,3}


# ========= Using the fucntion =============

# Specifying parameters
length_rec, width = 2,2.5

per,area = perimeter_area_rect(length_rec,width)

print(f'--> Perimeter: {per} and Area = {area} \n')







