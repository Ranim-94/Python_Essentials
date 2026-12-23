

class Employee_deco:
       
       
       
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
       
       @property
       def email(self):           
              print(self.first,'.',self.last,'@company.com')
       
       @property       
       def fullname(self):
              print('First name is:',self.first , 'and last name',
                    end = '')  
              print(' is:',self.last,'\n')
        
       '''
       this method will have a the same name as the property
       
       and now we can use to set the full name and it will print the 
       
       full name also
       
       '''
       @fullname.setter # use fullname as setter also
       def fullname(self,name):
                             # split on the space and unpack
              first , last  = name.split(' ') 
              self.first  = first
              self.last = last
              
              
