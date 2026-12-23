


'''
In this file, we will create our custom context managers

using classes, to understand what is going on

'''


# Class Creation

class Open_File():
       
       def __init__(self,filename,mode):
              
              self.filename = filename
              self.mode = mode
              
       def __enter__(self):
              
              # this will create the file instance
              self.file = open(self.filename, self.mode)
              return self.file
       
       def __exit__(self, exc_type,exc_val, traceback):
              self.file.close()
              

# Start to use Conetext manager using the class Open_File
              
with Open_File('sample_3.txt','w') as f:
       
       
       '''
       We call the class Open_File by specifyin the attribute
       
       becasue there is the with keywor, it will invoke the enter
       
       method of Open_File class, and we will have create object
       
       which will be assigned to f
       
       that's why we can use the f.write()
       
       '''
       
       f.write('\n')
       
       f.write('Testing Class Context Manager')
       


       
'''
When exiting the block of the context manger, it will call

the exit mehtod and close the file

'''       









              