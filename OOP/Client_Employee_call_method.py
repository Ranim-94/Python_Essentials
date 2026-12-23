

from Classes_Functions.Class_Employee import Employee


'''
--> Goal: Explain the __call__ method

Any class which has the implementation of the call method
is called a ca


This allow us to invoke the __call__ via the instance as we are using 

some function
       --> instance_name(arguments passed)
       
       it equivalent to instance_name.call(arguments passed)
'''

# Instantiating

emp1 = Employee(first = 'Ranim',last = 'Tom',
                salary = 60, age = 25)


emp1(hour_works = 23)









