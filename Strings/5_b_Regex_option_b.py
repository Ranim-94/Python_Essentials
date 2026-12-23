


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

'''
let's try to detect Ha HaHa
'''

# first we specify the pattern we want to search for
pattern = re.compile(r'\bHa')

matches = pattern.finditer(text_to_search)

'''
finditer return an iterator which contains all the matches
'''

for match in matches:
       print(match)
       
'''
Results:
     <re.Match object; span=(68, 70), match='Ha'>
     <re.Match object; span=(71, 73), match='Ha'>  
     
\b will give us bondary word, so at the beginiing

       - It gives us the first Ha
       - since we have a space then a Ha, so it gives us the second Ha
       - But the third Ha won't be given since it is at the end
              - It is not considered as word boundary
              
If we use \B it will give us the third Ha              
              
'''       
       

