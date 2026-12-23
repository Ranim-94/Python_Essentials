


import  re

sentence = 'Start a sentence and then bring it to an end'

'''
The ^ search for patterns with the start of the string
The $ searh for patterns with the end of a string
'''

# first we specify the pattern we want to search for
pattern = re.compile(r'^Start')

matches = pattern.finditer(sentence)

'''
finditer return an iterator which contains all the matches
'''

for match in matches:
       print(match)
       
       
# Searching for a pattern at the end: use the $ sign

# first we specify the pattern we want to search for
pattern = re.compile(r'end$')

matches = pattern.finditer(sentence)

for match in matches:
       print(match)