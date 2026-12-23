


'''
First way to open a file in python is to use
the open method, and choose what mode we are in
'''

file = open('test.txt','r')

print(file.read())


# Always remember to close the file
file.close()

#%% Second Way: using context manager


with open('test.txt','r') as file:
       
       '''
       Notice that the file variable is now after the as keyword
              - previous method: file = open('test.txt','r')
       '''
       # first way
       f_contents_1 = file.readlines()
       
       print('Using readlines method:',f_contents_1,'\n')
       
       '''
       It will return a list containning first line in the first element
       Second line  in the second elements
       
       Also it will show the break line characters
       '''
       # Second way
       
       f_contents_2 = file.readline() # without s
       
       print('Using readline method:',f_contents_2,'\n')
       
       
       '''
       When using context managers, we don't need to close the file
       manually, it will close it directly once we exit the with block
       '''
       
       
       
       
       