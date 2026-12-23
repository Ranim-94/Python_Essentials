


'''
Tuples are like list but with major difference:
       - they are immutable
       
They are used in case we want to store sequential data
in which we don't want to modify them
       - we can access an item usning [index]
       - we can loop through them
       - but we can't do an assignment
              - tuple_name[0] =  some value
              
              
Because tuples are immutable, they don't have allot of methods
like list becuase we don't want to change the items inside them
we just want to use them
       
'''

courses = ('History','Math','Chemistry','Physics')


print('- Courses is:',courses,'\n')


'''
Trying to do an assignment
'''

courses[0] = 'Biology'

'''
It will print in the console:
       - TypeError: 'tuple' object does not support item assignment
'''