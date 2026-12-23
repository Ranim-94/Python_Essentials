



'''
To illustrate the concept of Context Managers, we first begin with 

a simple file operation

'''


# Creating the file in writing mode
f = open('sample_1.txt','w')

f.write('First Sentence we write.')

# We need to remember to close the file

f.close()

# Now we will use context managers

'''
Context managers is created via the with keyword
'''

with open('Sample_2.txt','w') as f:
       f.write('First Sentence in the second file, using context managers')
       
'''
This will give the same effect as using traditional steps for file manipulation


Notice that when using context managers, we dindn't need to close the file

It will close it automatically

'''



