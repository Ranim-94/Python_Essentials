


'''
Comprehension can also be used  with other data structures than lists

We will do an example with dictionaries
'''

list_number = [0,1,2,3]


list_first_names = ['Bruce','Clark','Peter','Logan','Wade']


list_heros_names = ['Batman','Superman','Spiderman','Wolverine','Deadpool']


'''
Using the zip function
       - The function takes in iterables as arguments and returns an iterator
       - iterator generates a series of tuples 
              containing elements from each iterable.
       - accept any type of iterable, such as files, 
              lists, tuples, dictionaries, sets, and so on
       - zip will create matched tuple from the lists entries
       
If you use zip() with n arguments, 
then the function will return an iterator 
that generates tuples of length n. 
'''



zipped = zip(list_first_names,list_heros_names)

'''
- If you’re working with sequences like lists, tuples, or strings, 
then your iterables are guaranteed to be evaluated from left to right

- For other types of iterables (like sets), you might see some weird results

because the sets store elements in no particualr order
'''


print('Heros name and real name using zip function: \n')

for item in zipped:
       print(item)
       
'''
Back to the exercice:
       - I want a dictonary {'name':'hero'} for each name,hero in zip(names,heros)
'''

# Using a for loop

dict_hero = {}

for name, hero in zip(list_first_names,list_heros_names):
       dict_hero[name] = hero
       
print('Dictonary name:hero using a for loop is:\n',dict_hero,'\n')

'''
Using Comprehension to build the dictonary

It will be the same concpet as list comprehension, however since 
we are building a dictionary, we use {} instead of []

       - Syntax of dictionary comprehension:
              {expression for clause followed by if else (this is optional)}
'''

dict_hero_comprehension = {name:hero for name, hero 
                           in zip(list_first_names,list_heros_names)}

print('Dictonary name:hero using a dictonary comprehension is:\n',
      dict_hero_comprehension,'\n')



