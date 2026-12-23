


'''
One last block is the finally block:
       - this block will get executed all the time
       whether we have exception or not
       
       - we can put it some code that we may want
       to be executed always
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
       
finally:
       
       print('- Here the code is always executed !')