



'''
If we work with default argument which are immutable

such as integers and strings, we will not

get the unexpected behavior we get in case

of default mutable data type such as lists


This file shows that working with immutable data type

as default argument won't cause any probleme.
'''

def perimeter_area_rect(length = 1, width = 1):
       
       '''
       This function computes the area and the perimeter
       of a rectangle
       
       It has default arguments of 1 for both variables
       '''
       
       
       # length = 1, width = 1 are default values
       per = 2*(length + width)
       
       area = length * width
       
       print('Perimeter is:',per,
             'and area is:',area,'\n')




def main():
       
       length , width = 3, 4

       perimeter_area_rect(length, width)
       
       # let's try with default argument
       print('- Trying with default arguments')
       
       
       perimeter_area_rect()
       
       '''
       Output:
              Perimeter is: 4 and area is: 1 
       '''
       
       perimeter_area_rect()
       '''
       Output:
              Perimeter is: 4 and area is: 1 
       '''
       
       perimeter_area_rect()
       
       '''
       Output:
              Perimeter is: 4 and area is: 1 
       '''
       
       
       '''
       In this time, the default arguments will
       work normally since integers data type
       
       are immutable
       
       But if we work with mutable data type, we need
       
       to use None and do as before
       '''
       


# calling main()
main()       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
      