


'''
This file deals with slicing and indexing in lists
'''

list1 = [2, 3, 5, 7, 9, 1]

start = 2

end = 4

print('List we are working on:',list1,'\n')

print('- list1[2 : 4]:', list1[start:end],'\n')

'''
The end is exclusive:
       - it will takes (end - 1)
       - in other words it is a limit, so it won't be reached
'''


print('- list1[1 :]:', list1[1:],'\n')


'''
list1[1 :] = list1[1: len(list1)]

       - At a first glance, we think that this statement
       will give us an output from 2 --> 9
       
       - But recall that we are counting from 0 in python indexing,
       
       so the last element in a list have an index len(list1) - 1
       
       So in the output we will have the last element indeed
       
       
As a rule of thumb:
       
       - list1[start:end]: gives element from start -- > end - 1
       
       - if end  = len(list1)
              - start --> last element in the list
       
'''



print('Demo for shorthand slicing \n')


'''
list1[ : 2]  =  list1[0 : 2]

list1[3 : ] = list1[3 : len(list1)]
'''

index = 2

print('list1[ :index ]:', list1[:index] ,'\n')


print('Demo for Negative indexing and slicing \n')

'''
Python let us work with negative indexing

       - [-1] always refer to the last element in the list
       
       - list1[1 : -3] = list1[1 : -3 + len(list1)].

       - list1[-4 : -2] = list1[-4 + len(list1) : -2 + len(list1)].

'''



start = 1

end = -3

print('list1[ 1:-3 ]:', list1[start:end] ,'\n')

end = -2

print('list1[ 1:-2 ]:', list1[start:end] ,'\n')

