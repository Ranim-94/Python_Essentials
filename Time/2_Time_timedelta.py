


'''
This file will talk about time delta

       - timedelta is the difference between 2 times
'''


import datetime


# Returning the day in year-month-day format

time_today = datetime.date.today()

print('Printing today is:',time_today,'\n')

# Adding a duration : 7 days from the current day


time_delta  = datetime.timedelta(days = 7)

# Suppose we want to know what was the date from 7 days (or any other duration)
# we can use timedelta

date_before = time_today - time_delta 

print('Printing the date before is:',date_before,'\n')


# Rule of thumb:

'''
If we add date +(-) time delta =  we get another date

If we add date1 +(-) date2  = we get a time delta
'''

# Example 2:

'''
Let's say we want to know how many days do we have untill we finish certain 

task (so the time left)

We need to subtract the current day - the future date
       - this will give a time delta

'''

year = 2021

month = 6

day = 24

deadline = datetime.date(year,month,day)

print('First example of year month day:',deadline,'\n')

time_left = deadline - time_today

print('The time left for the deadline is:',time_left,'\n')

print('The time left for the deadline in days format is:',time_left.days,\
      ' days\n')

print('The time left for the deadline in seconds format is:', \
      time_left.total_seconds(),'seconds \n')


