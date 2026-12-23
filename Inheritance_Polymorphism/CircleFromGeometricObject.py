from GeometricObject import GeometricObject
import math

class Circle(GeometricObject): 
    '''
    Circle class extend the GeometricObject base class
    '''
    def __init__(self, radius):
        super().__init__() # superclass initializer
        self.__radius = radius

    def getRadius(self):
        return self.__radius

    def setRadius(self, radius):
        self.__radius = radius

    def getArea(self):
        return self.__radius * self.__radius * math.pi
  
    def getDiameter(self):
        return 2 * self.__radius
  
    def getPerimeter(self):
        return 2 * self.__radius * math.pi

    def printCircle(self):
        print(self.__str__() + " radius: " + str(self.__radius))
        
        
    # 
    
    '''
    Override the __str__ method defined in GeometricObject
    To override a method:
           
    the method must be defined in the subclass
    
    and use the same header as in its superclass
    
    
    '''
    def __str__(self):
           return super().__str__() + " radius: " + \
           str(self.__radius)
        
        
        
        
