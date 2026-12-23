
'''
Decorator are functions which:
       - accepts some function as argument
       - add some functionality to the function passed as argument
              wihtout altering the source code of the function passed
       - return other functions

'''


def decorator_function(original_function):
       
       def wrapper_function():
              
              '''
               adding extra code which add some
               
               functionlity to the original_function
              '''
              
              print('Wrapper exectued this before',
                    original_function.__name__,'\n')
              
              
              
              # executing the original function
              return original_function()
       
       # returning the inner function unexecuted
       return wrapper_function


def display():
       print('display function ran')
       
       
decorated_display = decorator_function(display)
'''
The variable decorated_display now is eqaul to the wrapper_function

and it is waiting to be executed 

The wrapper_function function in  this implmentation will execute the display
function
'''


decorated_display()


'''
Decorator will allow us to add some functionality to the original 
function without altering its source

The extra code is added in the wrapper_function

See the previous file and compare
'''

#%% Using the @ annotator

'''
we will do the same thing, but using the @, and it will give the same result

'''

def decorator_function(original_function):
       
       def wrapper_function():
              
              '''
               adding extra code which add some
               
               functionlity to the original_function
              '''
              
              print('Wrapper exectued this before',
                    original_function.__name__,'\n')
              
              
              
              # executing the original function
              return original_function()
       
       # returning the inner function unexecuted
       return wrapper_function


# using the @ at the original function
@decorator_function
def display():
       print('display function ran')


# Invoking
       
display()

'''
Because we have use the @decorator_function, now we can use directly

display function instead of wrtinng this:
       
       display = decorator_function(display)
       

'''











