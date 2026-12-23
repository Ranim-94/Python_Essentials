# -*- coding: utf-8 -*-
"""
Created on Wed Feb 12 03:40:59 2020

@author: USER
"""

list_1 = [2,3,4]

list_2 =[7,8,9]

print('Address of lists before assignment is:')

print()

print('list_1',id(list_1))

print()

print('list_2',id(list_2))

list_2  = list_1.copy()

'''
By doing this assignment, list_1 will point to list_2 contents

and the content of list_1 will be deleted

'''

print()

print('Address of lists after assignment is:')

print()

print('list_1',id(list_1))

print()

print('list_2',id(list_2))

print()

print('Content of list2')

for i in list_2:
       print(i)
       
       

print('list_2[0] after assignment is',list_2[0])

print('list_1[0] after assignment is',list_1[0])

print('list_2[1] after assignment is',list_2[1])

print('list_1[1] after assignment is',list_1[1])

print()

list_2.append(10)

print('List_1 Content after appending an element in list_2',list_1)


