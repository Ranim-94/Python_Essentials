



'''
Multiple Exception blocks

The file 2_b was printing custome message, instead we can
print the error directly using the (as) operator in front
the error keyword.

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
       