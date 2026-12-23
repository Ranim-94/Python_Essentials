
from Classes_Functions.Class_Employee import Employee

# Instantiating

emp1 = Employee(first = 'Ranim',last = 'Tom',
                salary = 60, age = 25)

'''
We can notice that when instantiating, we are skippin the 
self parameter and directly begin with first = 'Ranim'

This because emp1 is actually refereced by self behind the sceens
'''



'''
Since we are using the method directly on the instance

emp1 , we don't need to pass the self parameter, it will be pass

automatically

'''
emp1.fullname()

'''
Another way to call a mehtod is using the syntax

Class.method(instance)

'''

Employee.fullname(emp1) # here self = emp1  

'''
Since we have used the class now, we need to pass the instance as 

argument

'''

# Creating another instance
emp2 = Employee(first = 'Karim',last = 'Tom',
                salary = 60, age = 21)


print('- Class attributes for both instances: \n',
      ' --> For ',emp1.first,':',emp1.logo,'\n',
      ' --> For ',emp2.first,':',emp2.logo,'\n')

'''
Remember that the class attributes are common to all instances

whether the instance attributes are specific for each instance
we create
'''







