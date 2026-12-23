

class Employee:
       '''
       self is related to the instance this class will create
       
       When we pass an instance to some method, it will be passed
       using the self argument
       
       __init__ is like the constructor
       
       '''
       def __init__(self,first,last,age,salary):
              self.first = first
              self.last = last
              self.age = age
              self.salary = salary
              self.email = first + '.' + last + '@company.com'
              
       def fullname(self):
              print('First name is:',self.first , 'and last name',
                    end = '')  
              print(' is:',self.last,'\n')
              
              