


'''
Now we will apply an example other than copying

Let's say that we want to compute the square of each element

in a list and append it
'''


list_number = [1,2,5,6,7]

# Creating an empy list

list_number_2 = []


# Creating an empy list

for item in list_number:
       list_number_2.append(item*item)
       
print('The Square of number using for loop:',list_number_2,'\n')


'''
Using list Comprhension

Recall the Syntax:
       - [expression for clause followed by if else (this is optional)]
              - A bracket
              - the expression is usually what we want as output
'''

list_number_3 = [item*item for item in list_number]

print('The Square of number using Comprehension:',list_number_3,'\n')



