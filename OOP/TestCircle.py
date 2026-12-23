

'''
Classes_Functions is a folder wihch contains
Classes and Functions

'''

# Class_Circle is a module contains the implementation of Cicle Class
from Classes_Functions.Class_Circle import Circle

from Classes_Functions.Methods import printAreas 




def main():
    # Create a circle with radius 1
    circle1 = Circle() # default value of radius
    
    print("The area of the circle 1 of radius",
        circle1.getRadius(), "is", format(circle1.getArea(),".2f"))

    print()

    # Create a circle with radius 25
    circle2 = Circle(25)
    print("The area of the circle 2 of radius",
        circle2.getRadius(), "is", circle2.getArea())
    
    print()

    # Create a circle with radius 125
    circle3 = Circle(125)
    print("The area of the circle 3 of radius",
        circle3.getRadius(), "is", circle3.getArea())

    print()   

    # Modify circle radius
    
    r_2 = 100
    circle2.setRadius(r_2)
    print("The area of the circle 2 of radius", 
        circle2.getRadius(), "is", circle2.getArea())
    
    # Test for mutable object
    circle_mutable = Circle(4)
    
    # Print areas for radius 1, 2, 3, 4, and 5.
    n = 5
    
    # when we pass the reference circle_mutable, this object is mutable
    # so it will change also 
    
    printAreas(circle_mutable, n)

    # Display the radius of circle_mutable and times
    print("\nRadius is", circle_mutable.getRadius())
    print("n is", n)

main() # Call the main function
