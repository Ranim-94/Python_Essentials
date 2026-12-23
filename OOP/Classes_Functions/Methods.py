

# Print a table of areas for radius 
def printAreas(c, times):
    print("Radius \t\tArea")
    while times >= 1:
        print(c.getRadius(), "\t\t", format(c.getArea(),".2f") )
        
        '''
        
        Since object in python are mutable, we didn't need to do
        
        an assignment for the radius as this:
               
               c.radius = c.setRadius(c.getRadius() + 1) 
               
        Directly the radius will change       
        
        '''
        c.setRadius(c.getRadius() + 1) 
        times -= 1  