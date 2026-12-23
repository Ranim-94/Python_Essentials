
'''
     Construct a circle object using init method 
   init is a constructor which:
   - create the object in memory
   - initilize the object with initial value
   
'''  


import math 

class Circle:
 
     def __init__(self, radius = 1):
           self.__radius = radius
        
     def setRadius(self,radius):
           self.__radius = radius

     def getRadius(self):
           
           # leading score means that the 
           # radius field is private
           return self.__radius

     def getPerimeter(self):
         return 2 * self.__radius * math.pi

     def getArea(self):
         return self.__radius * self.__radius * math.pi
 
  
       