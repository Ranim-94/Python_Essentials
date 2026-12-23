



'''
- Comprehesion is another way to work with list in a more shorter way

- Syntax:
       - [expression for clause followed by if else (this is optional)]

- First, we will do some example using for loop with lists, and then

redo the same example using comprehesion and see the advantages
'''


list_number = [1,2,5,6,7]

# Creating an empy list

list_number_2 = []

'''
We will copy the first list into the empty list
using a for loop
'''

for item in list_number:
       list_number_2.append(item)
       
print(list_number_2,'\n')


'''

Doing the same thing using comprehesion
'''

list_number_3 = [item for item in list_number]

'''
Note that the item in the expression must be the same in for clause part
       - In other words, this is wrong: 
              list_number_3 = [output for item in list_number]
              Correction:
                 list_number_3 = [output for output in list_number]    
'''

print('Copying using list comprehension:',list_number_3,'\n')








