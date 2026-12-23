



'''
To recap, we have 2 things:
       
       1) datetime.date(year,month,day)
       
       2) datetime.time(hours,minutes,seconds,micro_seconds)
       

In this file, we work with datetime.datetime which gives all of these
       
'''

import datetime



# We see the difference between 3 different constructors

date_today = datetime.datetime.today()
'''
datetime.today(): returns the local time with a time zone of None
'''

date_now = datetime.datetime.now()
'''
datetime.now(): 
       -same as datetime.today()
       - but it give us an option to pass an option of a timezone
'''


date_utc_now = datetime.datetime.utcnow()

print('datetime.today():',date_today,'\n')

print('datetime.now():',date_now,'\n')

print('datetime.utcnow():',date_utc_now,'\n')







