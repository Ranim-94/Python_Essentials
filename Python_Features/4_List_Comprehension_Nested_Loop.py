


'''
Question: We want a (letter,number) pair for each letter 'abcd' and each number

in '0123'
       - It is like pring all the pairs

'''

list_number = [0,1,2,3]


list_pairs = []

letters = 'abcd'

for item_letter in letters:
       for item_nb in list_number:
              list_pairs.append((item_letter,item_nb))
              

print('List pairs using for loop is:',list_pairs,'\n')


'''
Using Comprehension

Recall the Syntax:
       - [expression for clause followed by if else (this is optional)]
              - A bracket
              - the expression is usually what we want as output

'''
list_pairs_comp = [(letter_value, nb_value) for letter_value in letters 
                   for nb_value in list_number]

'''
Note that the expression (letter_value, nb_value) must be the same in the 

clause of for
'''

print('List pairs using Comprehensionis:',list_pairs_comp ,'\n')







