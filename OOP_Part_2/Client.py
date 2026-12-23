
from Employee import Employee

# Instantiating

emp1 = Employee(first = 'Ranim',last = 'Tom',
                salary = 60, age = 25)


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

