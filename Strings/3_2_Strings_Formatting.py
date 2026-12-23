


'''
This file will talk about string formatting
'''

person_dict = {'name':'Jenn','age':23}


sentence_1 = \
'My name is {} and I am {} years old'.\
format(person_dict['name'],person_dict['age']) 

print('Sentence is: {} \n'.format(sentence_1))


'''
Acessing fields of data structure

We can use {number [field]} to symplify even more
'''

sentence_1 = \
'My name is {name} and I am {age} years old'.format(**person_dict)

'''
The {0} is for the variable we are passing to format() method
       - In this case it is the dictionary person
       - we type the field, in this case it is the key    
'''

print('--> Simplified Version: {} \n'.format(sentence_1))





