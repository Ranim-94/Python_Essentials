



first_name = 'Ranim'

last_name = 'Tom'

sentence = '--> My name is {} {} \n'.format(first_name,last_name)

print(sentence)

'''
Now if we have allot of variables, we need to track whihc variable
mathces to what {}


F-strings are much simpler to use and no tracking is required
'''

sentence = f'- My name is {first_name} {last_name} \n'

print(f'--> Using f strings:\n {sentence} \n')

'''

In f-strings:
       - we place f in front of the strings to indicate to python we are using
       f strings
       
       - we directly put the variable inside the placeholder
'''

# Working with dictionaries

person_dict = {'name':'Jenn','age':23}

sentence = f"--> My name is {person_dict['name']} and I am {person_dict['age']} years old"

'''
Notice that we put double quotation "" to begin and end our strings

If we use single quotation as in scripts before,

the string variable will end up early since the key of the dictionary contains
also single quote
'''

print(sentence)



