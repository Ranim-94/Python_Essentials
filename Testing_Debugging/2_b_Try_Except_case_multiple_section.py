



'''
Multiple Exception blocks

The file 2_a was having single statement in the
try block

In this file: handle multiple statment
       - we will take the case where we did 
       a bad assignment
       - bad assignment have a reserved key word
       called 
       
       
Rule: when handling multiple exception, be sure
that we put the specific error in the top
and the more general down, otherwise it will 
execute always the more general block
and we won't have the chance to know the specific error
if it exists.
'''


try:
       
       print('- Hello we are in the try block \n')
       
       f = open('test_file.txt')
       
       # doing wrong assignment
       
       a = bad_var
       
       
except FileNotFoundError:
       
       '''
       - general syntax in the excep statement:
              - except some keyword
              
       - usually the keyword will be some error type
       such as FileNotFoundError or other types
              
       - If we write except Exception:
              - the Exception keyword catch all types
              of exceptions (of errors), so it is very
              general. Usually we want to be more specific
              
       '''
       
       print('- The file does not exist \n')
       
except Exception:
       
       print('- Something went Wrong \n')
       