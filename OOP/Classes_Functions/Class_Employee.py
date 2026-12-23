

class Employee:
       
       # Class attribute       
       logo = 'Hello to work'
       
       '''
       The logo variable is calle class attribute
       and this attribute is common between all instances we creat
       '''
       

       def __init__(self,first,last,age,salary):
              
              '''
              These are instance attribute
              which are specific to each created instance.
              '''
              
              self.first = first
              self.last = last
              self.age = age
              self.salary = salary
              self.email = first + '.' + last + '@company.com'
              
              
              '''
              --> self is related to the instance 
              this class will create
              
              When we pass an instance to some method, it will be passed
              using the self argument
              
              __init__ is like the constructor
       
              '''
              
       def fullname(self):
              print('First name is:',self.first , 'and last name',
                    end = '')  
              print(' is:',self.last,'\n')
              
              
       def __call__(self,hour_works):
              
              print('- ',self.first,'need to work',hour_works,'\n')
              
              
              
              
              
              
              