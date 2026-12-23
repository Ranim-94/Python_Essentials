



message = 'Hello World'


print('************ Some Mehtods ************ \n ')

print('--> How many l character do we have:',message.count('l'),'\n')


print('--> How many Hello we have:',message.count('Hello'),'\n')

# Replacing a string


new_message = message.replace('World','Universe')


print('--> New message is:',new_message,'\n')

# Concatenation


print('************ Concatenation ************ \n')

'''
We have several methods to concatenate strings together
       
       1) Using the + operator
       2) Using formatted string
       3) Using f strings 
              - only avaialable in python 3.6 and higher

'''

text_1 = 'Ranim'

text_2 = 'Tom'


all_text = text_1 + ' ' +  text_2

print('--> Full Name using + operator:',all_text,'\n')

'''
When using + opeartors, if we want some space,
we need also to add the space 


If we have some long strings to deal with, + opearators may
become confusing because we need to track them

So instead we use formatted strings
'''

all_text_2 = '{} {}'.format(text_1,text_2)

'''
In formatted strings, we have some placeholder {} for the variables,

and then we use the format method where we enter the varibales we 

wish to place

       - Notice that if we want some space, we can directly put some
       space wihtou explicity doing this such as in the + opeartor
'''

print('--> Full Name using formatted strings:',all_text_2,'\n')


all_text_f = f'{text_1} {text_2}'

'''
In f-strings: we directly place variables

inside the placeholder {}
'''

print('--> Full Name using f-strings:',all_text_f,'\n')

