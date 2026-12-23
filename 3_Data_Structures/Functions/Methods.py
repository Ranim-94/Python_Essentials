# -*- coding: utf-8 -*-
"""
Created on Sun Aug 11 17:27:19 2019

@author: USER
"""




def main():
       from Basic_Functions import perimeter_area_rect
       
       # Another method of importing
#       import function_rec 
       # If we use this method, the invoking syntax is changin as 
       # shown below in the code
       
       x = 1
       print("\t The value of x before incrementation is ",x)
       print()
       x = increment(x) # calling incremetn(n)
       print("\t The value of x after incrementation is ",x)
       print()
       
   
       # calling the functio using default values
       m_per, m_area = perimeter_area_rect() 
       
       print("\t The default value for the perimeter is",m_per,
             "and the default value for the area is",m_area)
       print()
       
       # mutiple assignment
       len, wid = 2,3
       
       m_per, m_area = perimeter_area_rect(len,wid)
       
       # another way of invoking the function
       # function_rec.perimeter_area_rect
       #  modul_name.function_name
       
#       m_per, m_area = function_rec.perimeter_area_rect(len,wid)
       
       print("\t The perimeter of the rectangle is",m_per,
             "and its area is equal to",m_area)
       

def increment(n):
       n = n+1
       print("\t The value of n inside the function is ",n)
       print()
       return n

main() # calling the main function
