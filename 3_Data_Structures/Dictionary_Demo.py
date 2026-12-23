




'''
This demo will cover the essential of working with 
dictionaries
'''


student = {'name':'John',
           
           'Age':25, 'courses':['Math','CompSci']
           
           }


print('--> Student Dictionary is:',student,'\n')

'''
The keys can be any immutbale type
       such as integer and string 
       (but usually we put strings because they are more descriptive)
'''

'''
Accessing an element: in dictionary we can access elements using
the key

       - either we put the key in []
       - or we can use the get() method
              - the get method is safer if we try to access 
              a key which doesn't exist, it will return
                     key not found
'''

print('--> Accessing Elements: \n')

print('Age:',student['Age'],'\n')

print('Age using get method:',student.get('Age'),'\n')

print('--> Trying to access non valid key:',student.get('Sport'),'\n')


'''
Try to add a new key
'''
student['Sport'] = 'Football'

print('--> Updated Dictionary:',student,'\n')


'''
Update Multiple values at once using the update() method:
       - it takes as argument also a dictionary
       - we can also add some key into it
'''

student.update({'Age':25,'Hobby':'Reading'})


print('--> Updated Dictionary Again:',student,'\n')


'''
Getting keys, values, or both
'''

print('--> Keys of Student Dictionary:',student.keys(),'\n')

print('--> Values of Student Dictionary:',student.values(),'\n')

print('--> Keys Value pair of Student Dictionary:',student.items(),'\n')


print('--> Looping through a dictionary: \n')

'''
We can loop like list way through the keys, values or both

       - Let's try to loop through both key and value
'''


for key,value in student.items():
       
       print('-',key,':',value,'\n')
       
       
       
