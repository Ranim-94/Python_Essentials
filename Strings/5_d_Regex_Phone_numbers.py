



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

# Try to matches the phone numbers

'''
The phone numbers are not the same, However they have similar pattern:
       3 digits then some metacharachter
       
       
We will try to write some regex to this pattern       
'''

# first we specify the pattern we want to search for
pattern = re.compile(r'\d\d\d.\d\d\d.\d\d\d\d')

'''
\d: for matching a digit
.: for any character
'''


matches = pattern.finditer(text_to_search)

'''
finditer return an iterator which contains all the matches
'''

for match in matches:
       print(match)


# Some Filtering: Matching only phone numbers with - or .

print('\n *********************************************** \n')

print('\n --> Matching only phone numbers with - or . : \n')

print('\n *********************************************** \n')

'''
To do this , we use character set [char(s) we want to match]
'''

# first we specify the pattern we want to search for
pattern = re.compile(r'\d\d\d[-.]\d\d\d[-.]\d\d\d\d')

'''
[-.]: this character set means that it will search for - or .

So if we have 333-- (multiple -) it wont take it
'''

matches = pattern.finditer(text_to_search)

'''
finditer return an iterator which contains all the matches
'''

for match in matches:
       print(match)
       
       
# Filtering: Matching numbers with 800 or 900  

print('\n *********************************************** \n')

print('\n --> Matching only phone numbers with 800 or 900 : \n')

print('\n *********************************************** \n')
     
 # first we specify the pattern we want to search for
pattern = re.compile(r'[89]00[-.]\d\d\d[-.]\d\d\d\d')

matches = pattern.finditer(text_to_search)

'''
finditer return an iterator which contains all the matches
'''

for match in matches:
       print(match)      




