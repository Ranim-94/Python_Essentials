from CircleFromGeometricObject import Circle
from RectangleFromGeometricObject import Rectangle

def main():
    circle = Circle(1.5)
    # we can directly invoke the __str__ method from Circle object
    print("A circle", circle) 
    
    '''
    
    The __str__() method is not defined in the Circle class,
    but is defined in the GeometricObject class. 
    
    Since Circle is a subclass of GeometricObject, __str__()
    can be invoked from a Circle object
    
    '''
    
    print("The radius is", circle.getRadius())
    print("The area is", circle.getArea())
    print("The diameter is", circle.getDiameter())
    
    rectangle = Rectangle(2, 4)
    print("\nA rectangle", rectangle)
    print("The area is", rectangle.getArea())
    print("The perimeter is", rectangle.getPerimeter())

main() # Call the main function
