





try:
       
       # trying to open a non existing file
       # by typing a wrong name for example
       f = open('___test_file.txt')
       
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
       
       
       '''
       What is the benifit of this try except block
       to users of our code ?
       
       If we didn't put this try except block, and we attempt
       to open a non existing file, we will get back a trace
       message of the call stack of the functions (which)
       
       can be helpful to developer.
       
       But maybe to users we don't want to display all this
       tracing, and we want to display only the error source
       directly in a clean way
       '''