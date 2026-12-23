


'''
This demo will cover set methods

       - remember that sets are data structures like list but
              don't accept duplicate elements
              
Sets are useful for doing searching , comparison using methods like

intersection, unions,difference,...
'''

set_a = {1,2,3,4,5}

print('--> Initial Set is:',set_a,'\n')

'''
Adding 1 element
'''

set_a.add(6)

print('--> After adding an element:',set_a,'\n')

'''
Adding multiplce elements:
       - update, which takes as an argument a list of values
'''

set_a.update([7,8,9])

print('--> After adding multiple element:',set_a,'\n')


'''
Operations
'''

s1 = {1,2,3}

s2 = {2,3,4}

s3 = {3,4,5}

s4 = s1.intersection(s2)

'''
s1.intersection(s2): we are seeing the elements of s2 which are in 

s1
'''

print('--> The elements of s2 which are in s1:',s4,'\n')


'''
Intersection is like we are seeing where the sets are overlapping among
each other
'''

s5 = s1.intersection(s2,s3)

'''
s1.intersection(s2,s3): we are seeing the elements of s2 and s3 
which are in s1
'''

print('--> The elements of s2 and s3 which are in s1:',s5,'\n')

       
s7 = s1.difference(s2)

'''
s1.difference(s2): we are seeing the elments of s1 which are not present
in s2
       - So this methods should return some elements from s1
       and not s2, since we are running the method difference() on
       s1
'''

print('--> The elments of s1 which are not present in s2 :',s7,'\n')

'''
Symmetric Difference:
       - It gives us the difference in 2 sets
'''

s7_sym = s1.symmetric_difference(s2)

print('--> The elments of which are not present in neither s1 and' 
      's2 are:',s7_sym,'\n')


'''
Multiple argument for difference method:
'''

s8 = s3.difference(s1,s2)


print('--> The elments of s3 which are not present in either s1 and ' 
      's2:',s8,'\n')


