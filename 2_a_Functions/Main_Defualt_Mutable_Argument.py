


'''
In this file, we see what is the problem when

we deal with default mutable argument such as lists

Default argument are executed once when the function

is called, and not every time the function is running

This file will do a demo for this and show the correct

adjustment for this

'''


def add_employe(emp_name , emp_list = []):
       
       '''
       This function will append employe name of type string
       
       In case we didn't use any list in the 2nd parameter
       
       it will be an empty list and it will append to this
       empty list
       '''
       
       emp_list.append(emp_name)
       
       print('Employe name list is:',emp_list,'\n')
       

def add_employe_modified(emp_name , emp_list = None):
       
       '''
       If None is passed (so no list as second parameter)
       it will create an empty list for us
       '''
       if emp_list == None:
              emp_list = []
       
       '''
       This function will append employe name of type string
       
       In case we didn't use any list in the 2nd parameter
       
       it will be an empty list and it will append to this
       empty list
       '''
       
       emp_list.append(emp_name)
       
       print('Employe name list is:',emp_list,'\n')
              



def main():

       # Trial

       emp_list = ['Corey','Jane']
       
       add_employe('John',emp_list)
       
       # trial with no list now
       
       add_employe('Ranim')
       '''
       Since we didn't pass any list in the 2nd argument,
       
       it will be assigned to the empty list
       
       --> so expected output is: ['Ranim']
       '''
       
       
       add_employe('Karim')
       '''
       Same as before --> so expected output (which is not:)
       
       ['Karim']
       '''

       # trying with modified function 
       
       print('- Trying with the modified add employe function: \n')
       
       add_employe_modified('Karim')
       
# Calling main()
main()
       
       
       
       
       