


'''
Goal of this demo:
       
       see different methods related to the list data structure
'''

courses = ['History','Math','Chemistry','Physics']

print('- Original Courses list is:',courses,'\n')

'''
Adding 1 element to the end of the list:
       - append()
'''

courses.append('French')

print('- Courses after appending:',courses,'\n')

'''
Adding 1 element at a certain location
       - insert(postion,element)
'''

courses.insert(2,'Biology')


print('- Courses after insertion:',courses,'\n')


'''
Adding multiple elements to a list:
       - extend method
'''

courses_2 = ['AI','Machine Learning']

courses.extend(courses_2)


print('- Courses after extension:',courses,'\n')



