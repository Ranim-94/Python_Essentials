


'''
In this file, we see how we can use * to unpack arguments 

when passing to a functions
'''


# First we create our example functions

def add_2_nb(a,b):
       
       return a + b 



def add_multiple_nb(a,b,*args):
       
       print('args are:', args, '\n')

       print('Type of args:',type(args),'\n')
       
       return a + b + sum(args)




def main():
       
       # testing function add_2_nb
       
       print('Sum of 5 + 6 is:',add_2_nb(5,6),'\n')

       # testing function add_multiple_nb
       
       
       
       print('Sum of 5 + 6 + x is:',add_multiple_nb(5,6,1,1,2),'\n')
       
       '''
       The extra terms (1,1,2): python will turn them into tuples
       
       and unpack these tuples using the unpacking opeartor *
       '''



main()
