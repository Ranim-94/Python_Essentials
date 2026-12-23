

'''

Now we will use decorator with functions which have arguments


Using the syntax in 3_1_Decorators.py, if we try to use decorator with function
which takes some argument, it won't work 


We need to add the parameters *args,**kwargs to wrapper_function  and
the original_function:
       
       - the * in python indicates that we can accept any number 
              of arguments
       - Naming convention:
              - args stands for positional arguments
              - kwargs stands for keyword arguments

'''


def decorator_function(original_function):
       
       def wrapper_function(*args,**kwargs):
              
              '''
               adding extra code which add some
               
               functionlity to the original_function
              '''
              
              print('Wrapper exectued this before',
                    original_function.__name__,'\n')
              
              
              
              # executing the original function
              return original_function(*args,**kwargs)
       
       # returning the inner function unexecuted
       return wrapper_function



# using the @ at the original function
@decorator_function
def display():
       print('display function ran')
       
       
       
# using the @ at the original function
@decorator_function
def display_info(name , age):
       print('Name is: ',name, 'and age is:',age,'\n')



# Calling
       
display()

display_info('Ranim' , 25)






