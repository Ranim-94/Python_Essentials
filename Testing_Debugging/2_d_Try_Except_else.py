



'''
We can also have an else block 
where we put the thing we want to execute them.

Note: 
       - the code we put in the else block can also 
       be put in the try block, 

       - but the idea is that in the try
       block, we are trying to catch the most 
       probable errors which can be made, 
       
       - so we keep it simple and put the executable
       code (which usually don't 
             have high chance to have some errors)

'''


try:
       
       print('- Hello we are in the try block \n')
       
       f = open('test_file.txt')
       
       # doing wrong assignment
       
       a = bad_var
       
       
except FileNotFoundError as e:
       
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
       
       print(e)
       
except Exception as e:
       
       print(e)
       
       
else:
       print(f.read())
       
       # closing the file
       
       f.close()
       