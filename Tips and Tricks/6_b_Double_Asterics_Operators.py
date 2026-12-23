


'''
The ** operator does something similar, but with keyword arguments. 

The ** operator allows us to take a dictionary of key-value pairs 

and unpack it into keyword arguments in a function call.
'''

# Example

# Creating a dictionary
data_info_dict = {'year':"2020",
                  'month': '01',
                  'day':"1"}

file_name = "{year} - {month} - {day}.txt".format(**data_info_dict)

print(file_name)