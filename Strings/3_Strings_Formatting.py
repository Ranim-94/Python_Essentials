


'''
This file will talk about string formatting
'''

person_dict = {'name':'Jenn','age':23}


sentence_1 = 'My name is ' + person_dict['name'] + ' and I am ' + \
       str(person_dict['age']) + ' years old'
       
'''
The + operator would work, but the disadavntages are:
       - we need to add space each time whenever we need
       - if we an integer we need to caste using str()
'''

print('--> Using + operator:',sentence_1,'\n') 

'''
Using string formatting
'''

sentence_1 = \
'My name is {} and I am {} years old'.format(person_dict['name'],person_dict['age'])   

'''
String formatting is much cleaner
       - we type the sentece normally
       - no casting using str() is needed
       
       
--> How to use string formatting:
       - after we finish our sentence, we use the .format method
       - the variables inside format() will be putted inside {} called 
       placeholder
       
'''
       

print('--> Using string formatting:',sentence_1,'\n') 


'''
We can also put numbers inside place holder to indicate the order of variables
we  pass into format()
'''
sentence_1 = \
'My name is {} and I am {} years old'.format(person_dict['name'],person_dict['age'])

print('--> Using string formatting and numbers inside {}:',sentence_1,'\n')  


'''
This is useful if we have some repeated string we need to type
'''
       
# Example

tag = 'h1'

text = 'This is a headline'

sentence_1 = '<{0}>{1}</{0}>'.format(tag,text)

print('--> Repeated Variables:',sentence_1,'\n')

       






