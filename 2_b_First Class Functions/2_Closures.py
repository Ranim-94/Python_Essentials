



def outer_function():
       
       message = 'Hi'
       
       def inner_function():
              
              '''
              This inner function will have access to the local variables
              created in the same scope of the outer_function
              
              In other words, it can remembers variables which are not
              in the scope of inner_function
                     - such variables are called free varibales
                            - message is a free variable in this case
                            since it was created outside the scope
                            of inner_function()
              '''
              print(message,'\n')
              
       return inner_function


my_func_var = outer_function()

'''
Here we are exectuting outer_function(), since we are using ()

When executing outer_function(), it will return the inner_function

but the inner function wont execture anything since no () are used

'''

print(my_func_var.__name__) # output is: inner_function

# Executing my_func_var several times

for i in range(4):
       my_func_var()
       print()

'''
The important thing to notice is even when outer_function finishes executing

so by logic, all the local variables should be disapper, so message should also

- However, message is acessed by the inner_function, and when executing it using

the variable my_func_var, it has remmeber the message variable, this is closure


- A closure is some inner function which remmebers the variable passed into it,
defined in the same scope as this inner function

'''
       
       

