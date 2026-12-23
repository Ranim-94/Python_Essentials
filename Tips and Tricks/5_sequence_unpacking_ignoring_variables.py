


'''
In this file, we see how we can use sequence unpacking in many ways

       - ignorig a variable using _
       - using the * in front of a variable
              - 2 ways

'''

# First way

tuple_1 = (1,2)

a,b = tuple_1

'''
In python sequences (like tuples, lists,...) can be unpacked

This is equivalent to:
       a = tuple_1[0]
       b = tuple_1[1]
'''

print('- a and b using sequence unpacking is:',a,b,'\n')

# Ignoring some returned value

'''
In python, if we want to ignore some value, we use _
'''

c, _ = tuple_1

print(' -Ignoring demo: priting c value with sequence unpacking',c,'\n')


# using star '*' in front a variable

'''
Suppose we have 3 variables to assgined and the tuples cotained 6 for example
'''

a,b,*c = (2,4,3,3,4,5)

'''
the * in front of c variable tells python to assign the rest 
of the tuples to c
'''

print('- Demo using * in sequence unpacking:\n')

print('a is:',a,'\n')

print('b is:',b,'\n')

print('c is:',*c,'\n')

'''
notice that we print c and not *c 
'''


# using '*' and a variable after


a,b,*c ,d = (2,4,3,3,4,5,56,6,7,5)

'''
Here we are saying that we unpack the first 2 values

for a and b

then we unpack the last value for d

and the middle elements are assigned to c
'''


print('- Demo using * in sequence unpacking with another variable:\n')

print('a is:',a,'\n')

print('b is:',b,'\n')

print('c is:',c,'\n')

print('d is:',d,'\n')


