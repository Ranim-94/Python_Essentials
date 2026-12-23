# -*- coding: utf-8 -*-
"""
Created on Sun Aug 11 18:19:35 2019

@author: USER
"""

# inisde this file we can define several function
# each fuction has a different name

def perimeter_area_rect(length = 1, width = 1):
       # length = 1, width = 1 are default values
       per = 2*(length + width)
       area = length * width
       # python allow us to return multiple return values
       '''
       These returned values are actually stacked in tuples
       and in the main, they are unpacked
       '''
       return per,area

def printing_lists(lst):
       for i in lst:
              print(format(i,"<2d"),end = '')