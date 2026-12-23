



import os


# printing all the folders and subfolders and files


'''
The os.walk() is a generator which yield 3 tuples values

'''

# for dirpath, dirnames, filenames in os.walk(os.getcwd()):
       
#        print('Current path:',dirpath,'\n')
#        print('Directories:',dirnames,'\n')
#        print('File Names:',filenames,'\n')
       
       
# Working with os.path() 
       
       
# print the base name of a certain path       
print('- Printing the base name: ',os.path.basename(r'/tmp/test.txt'),'\n')

# print the root of a certain path

print('- Printing the root:',os.path.dirname(r'/tmp/test.txt'),'\n')


# get both the directory name and the base name 

print('- Splitting the path:',os.path.split(r'/tmp/test.txt'),'\n')

# check if a path exist

print('- Check if a path exist:',os.path.exists(r'/tmp/test.txt'),'\n')

# split the the extension

print('- Splitting the extension: ',os.path.splitext(r'/tmp/test.txt'),'\n')

'''
There is also:
       - os.path.isfile
       - os.path.isdir
'''

       
       