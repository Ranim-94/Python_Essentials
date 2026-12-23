

courses = ['History','Math','Chemistry','Physics']


'''
Suppose we want to turn our list into a string
separated by some charactere, let's say a dash -
       - we can use the join method
'''

print('- Original Courses list is:',courses,'\n')


course_str = ' - '.join(courses)

print('- String version of courses:',course_str,'\n')

'''
Now we want to do the opposite
       - we use the split() method
'''

new_list = course_str.split(' - ')

print('- List from string is:',new_list,'\n')

