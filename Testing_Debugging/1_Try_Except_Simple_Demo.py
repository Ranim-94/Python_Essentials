


'''
Exception are called like this because 
they are not what the program
expects.


In this file, we see the first method of debugging 
using try except block


General Rule: usually, the code will execute the try block,
and if something went wrong, it will go to except 
block and execute it.

'''


try:
       
       number_1 = int(input('Enter first number: '))
       
       number_2 = int(input('Enter second number: '))
       
       
except:
       
       print('The number entered is not an integer ! \n')
       
       '''
       Explanation:
       ------------
       In logic, the code in the try block will be exectuted
       if it is correct, the program will continue running
       
       If not, the program will exit the try block, and it will
       
       'handle' the error by going to the except block
       
       
       - This is a very useful debugginh techinque to catch the error.
       
       '''
       
       