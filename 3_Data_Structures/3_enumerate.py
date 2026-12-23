

'''
Enumerate give us the value in the list and 

the loop  counter iteration also

'''


# First we start with a bad pratice

'''
Suppose we want to access the index of iteration
along with the item
'''

names = ['Corey','Chris','Dave','Travis']

index = 0

for value in names:
       print(index,value,'\n')
       
       index += 1
       
# Moving to the good practice
       
'''
Instead of using a separate variable as index
we can use directly the enumearate function
'''       

print('- Using enumerate function:\n')

for counter,value in enumerate(names):
       print(counter,value,'\n')
       
'''
If we want to start counting from 1 for example
instead of 0, we can specify this inside the 
enumerate function
'''
print('- Counting from 1 in enumerate function: \n')

for counter,value in enumerate(names , start = 1):
       print(counter,value,'\n')


       
       
       
       

