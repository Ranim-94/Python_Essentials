


'''
Regular Expression

       --> goal: match any pattern of text
'''

import  re

text_to_search = """ 
abcdefghijklmnopqurtuvwxyz
ABCDEFGHIJKLMNOPQRSTUVWXYZ
1234567890
Ha HaHa

MetaCharacters (Need to be escaped):
. ^ $ * + ? { } [ ] \ | ( )
coreyms.com
321-555-4321
123.555.1234
123*555*1234
800-555-1234
900-555-1234
Mr. Schafer
Mr Smith
Ms Davis
Mrs. Robinson
Mr. T
"""

sentence = 'Start a sentence and then bring it to an end'


# first we specify the pattern we want to search for
pattern = re.compile(r'abc')

matches = pattern.finditer(text_to_search)

'''
finditer return an iterator which contains all the matches
'''

for match in matches:
       print(match)
       
'''
The span(2,5) is the index where the match begins
'''      

print(f'--> Printing the pattern:\n {text_to_search[2:5]} \n')




