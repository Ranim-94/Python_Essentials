

'''
In this file, we see how to work with time

We have 2 types of date:
       
       1) naive date, which are easy date to work with
       but don't give enough details for certain other topics like 
       timezone
       
       2) Aware date: these date which gives enough details to avoid confusion
       like timezone
       

In this file, we start with niave date since they are easy
       
'''

import datetime


# First we see how to work with year month day format

year = 2016

month = 6

day = 24


date_example = datetime.date(year,month,day)

'''
Be sure that in month we pass an integere wiht no leading 0
       - this is wrong: month = 07
'''

print('First example of year month day:',date_example,'\n')

# Output: 2016-06-24


# Working with day

time_day = datetime.date.today()

print('Printing today is:',time_day,'\n')

print('Printing the year using today():',time_day.year,'\n')

# Working with day of the weeks

'''
we have 2 methods in this case:
       -  weekday()
              - Monday is 0 and Sunday is 6
       
       - isoweekday()
       
              - Monday is 1 and Sunday is 7
'''

print('Printing the day of the week using weekday():',time_day.weekday(),'\n')


print('Printing the day of the week using isoweekday():', \
      time_day.isoweekday(),'\n')




