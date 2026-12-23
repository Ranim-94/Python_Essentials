


'''
In this example, we will use the full option of comprehension:
       - adding the if else condition
       - Append only the even numbers
'''


list_number = [1,2,5,6,7,8,9]

# Creating an empy list

list_number_2 = []


# Creating an empy list

for item in list_number:
       if item % 2 == 0: # appending even numbers
              list_number_2.append(item)
              
       
       
print('The even number list using for loop:',list_number_2,'\n')

'''
Using Comprehension

Recall the Syntax:
       - [expression for clause followed by if else (this is optional)]
              - A bracket
              - the expression is usually what we want as output
'''


list_number_3 = [item for item in list_number if item % 2 == 0]

print('The even number list using Comprehension:',list_number_3,'\n')

