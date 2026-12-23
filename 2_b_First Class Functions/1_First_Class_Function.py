

'''
The function square will be used throuhgout the file

'''

# Function Implementation

def square(x):
       return x*x
#%% Normal invoking

def main():
       
       
       '''
       Here we call the function square() in the normal way
       by assigning the argument (using keyword style)
       
       '''
       
       f = square(x = 5)
       print('The function is',square)
       
       print(f)
       

main()

#%% First Order function


def main():
       
       # assign the function square to a variable
       f = square
       
       '''
       - Notice that when assigning the function square to the variable f,
       we didn't use (), using () means that we want to execute the function
              - In this case, we don't want to do so yet
       
       
       - Assigining a function  to a variable is known as first order function
       '''
       
       print('The function is',square)
       
       print()
       
       print(f)
       
       '''
       Since f = square, both will return the object at the same memory address
       
       '''
       
       print()
       
       # Inviing the function square using the variable f
       print(f(x = 5))
       

main()

#%% Passing a function to another function as argument


'''
First we will implement some function called my_map which accepts 2 arguments:
       - some function
       - list

'''

# Implementing the my_map function
def my_map(func , list_arg):
       res = []
       for i in list_arg:
              res.append(func(i))
       return res

# Invoking my_map function
squares = my_map(func = square , list_arg = [1,3,5,6,7])

'''
Notice that when we use the my_map function, we pass the square function, but 
wihtout the ()
       - this is wrong: my_map(func = square() , list_arg = [1,3,5,6,7])


The advantage of doing this is that know we can pass any other function
to the my_map function 

'''

print(squares)
       

#%% Return a function from some other function

'''
Here we have 2 function:
       1) logger
              -  which taks a msg argument
       2) a nested function log_message() 
              - don't take any argument
'''

def logger(msg):
       
       # here this function don't take any argument
       # It just prints the msg we pass in for the logger function
       def log_message():
              print('Log:' , msg)
              
       # We are returning the log_message function       
       return log_message # notice that no () is used 


log_hi = logger('Hi !')
'''
We have assign the logger() to the variable log_hi
       - Notice that this time we have passed an argument
       which is the msg Hi !
       
       - logger('Hi !') will execute and it will find the function
       log_message
              - and log_message will be returned
              - the log_message will be assigned to the variable log_hi
              - This is called closure, in which will be explained later

So we can use log_hi as function also

'''


log_hi()

'''
The output will be: Hi!

Notice that it did remember the msg we passed in when calling assigning 
logger to the variable log_hi
'''





































