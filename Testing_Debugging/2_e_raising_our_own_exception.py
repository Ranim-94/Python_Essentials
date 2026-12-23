



'''
We can also raise our own exception, not only
the exceptions which python can search for them
       
       - When we say python search for these exceptions
       , we mean the reserved keyword errors such as 
       FileNotFoundError and so on.
'''


try:
       
       print('- Hello we are in the try block \n')

       a = 5
       
       if a == 5:
              
              raise Exception
       
       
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
       
except Exception:
       
       print('- We have raised the Exception !')
       