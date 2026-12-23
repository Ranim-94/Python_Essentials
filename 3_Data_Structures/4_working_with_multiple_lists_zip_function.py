



'''
Suppose we want to print some 2 values in the same time

where each value are in different lists
'''

names = ['Peter Parker','Clark Kent','Wade Wilson','Bruce Wayne']

heroes = ['Spiderman','Superman','Deadpool','Batman']

'''
Each of the 2 lists above contains the heros and its actual name

Spiderman --> Peter Parker

and so on

Task: print every name heros
'''

# first method: using enumearet function

print('- First method: using enumearet function \n')

for index,name_value in enumerate(names):
       
       hero_value = heroes[index]
       
       print(f'{name_value} is actually {hero_value}')



print() # Empty line

# Second method: using zip function

print('-Second method: using zip function \n')


for name_value,heroes_value in zip(names,heroes):
       
       '''
       -the zip function will return the items
       in a tuple
       
       - then we do sequence unpacking to use them in
       the iteration
       '''
       
       print(f'{name_value} is actually {heroes_value}')


'''
We can even work with more than 2 lists
'''

# working with 3 lists

print() # Empty line


print('- Working with 3 lists using zip function \n')


# adding a 3rd list

universes = ['Marvel','DC','Marvel','DC']



for name_value,heroes_value,universes_value in zip(names,heroes,universes):
       
       '''
       -the zip function will return the items
       in a tuple
       
       - then we do sequence unpacking to use them in
       the iteration
       '''
       
       print(f'{name_value} is actually {heroes_value} from {universes_value}')






