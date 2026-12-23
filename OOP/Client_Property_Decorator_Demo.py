


from Classes_Functions.Class_Employee_decorator import Employee_deco

# Instantiating

emp1 = Employee_deco(first = 'Ranim',last = 'Tom',
                salary = 60, age = 25)

# Since these methods are decorator, we don't need to use ()

emp1.fullname

emp1.email

# changing the first name of emp1 

emp1.first = 'Karim'

emp1.fullname

print('Email of emp1 after changing the first name is: ',end = '')

emp1.email

emp1.fullname = 'Ibrahim Tom'

print('Full name after changing is: ', end = '')

emp1.fullname

