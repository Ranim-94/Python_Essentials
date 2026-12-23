



import os


'''

dir(module name) will return different attribute and 
method available for the module
'''

#print(dir(os))

# Some function we uses in regular basis

# 1) printing the current working directory

print(os.getcwd(),'\n')

# Changing (Navigating) to some new directory

'''

We pass the new directory as string for os.chdir = change directory

'''

# os.chdir(r'E:\Reference\Computer Science')
# os.chdir(r'1_Programing Languages Fundamentals\Python\Python Projects')


print('--> Current Working Directory: \n \n',os.getcwd(),'\n')

# listing files and folder

print('--> Listing files and folder: \n \n',os.listdir()) 

'''
by default , listdir() will give the folder in the current directory

but we can pass some other directory as string and see the directories also

'''

# Making some new folders


os.makedirs('Os_Demo_2/Trial_2')



'''
There is also os.mkdir , but this function can't create sub

directory, so it is better to use os.makedirs even for 1 directory

'''

# Removing files

# Removing the folders just created
os.removedirs('Os_Demo_2/Trial_2')



'''
Also there is os.remove which delete 1 folder at a time

this is safer is we want to delete a specific folder
'''

# Getting some infromation about some file

# use the os.stat('Name of file or folder')


print('--> Size of 2_Os.py is:', \
      os.stat('2_Os.py').st_size,'\n')
       

# print('--> Size of Directory_2 is:', \
#       os.stat('Directory_2').st_size,'\n')















