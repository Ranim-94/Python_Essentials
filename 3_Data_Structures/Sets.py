




'''
Sets are data structures used to quick searching
       - it won't store duplicate elements
       - also it doesn't preserve order
'''

courses = {'History','Math','Chemistry','Physics'}

print('- First time we print courses:',courses,'\n')



'''
In the second time, the order will be different
because sets don't care about order

- However, in python 3.7 and above, the sets are now
preserving order
'''
print('- Second time we print courses:',courses,'\n')


'''
Sets are very optimized to do searching
       - we can use that the in keyword
       - It is called memberhsip test
'''
print('-->','Math' in courses,'\n')



'''
Another useful thing we can do is to test the commong things
between sets (exactly like math operation)
'''

art_courses = {'History','Art','Design','Physics'}

'''
Seeing common courses using the intersection()
'''

print('--> Common Courses are:',courses.intersection(art_courses),'\n')

print('--> Different Courses are:',courses.difference(art_courses),'\n')

print('--> All Courses are:',courses.union(art_courses),'\n')



