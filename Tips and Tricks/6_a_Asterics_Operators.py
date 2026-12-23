


'''

This demo will talk about Asteriks in front of varibales

Asterisks for unpacking into function call

'''

# First case: asterics in front of iterable

'''
When calling a function, the * operator can be used to unpack 
an iterable into the arguments in the function call:
'''
# Example:

list_fruits = ['banana','apple','tomato']

print('List of fruits is using list name:',list_fruits,'\n')

print('List of fruits is using list items:\n')

for item in list_fruits:
       
       print(item, sep = '\t',end = '')
       

print() # blank line
       
print('List of fruits using * operator:',*list_fruits,'\n')







