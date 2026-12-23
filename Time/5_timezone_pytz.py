


import datetime


import pytz

'''
pytz is a third package library which can works well with timezone
'''


#date_today = datetime.datetime

# this is the UTC time
date_utc_now = datetime.datetime.now(tz = pytz.UTC)

'''
tz = time zone
'''
print('datetime.now(tz = pytz.UTC)',date_utc_now,'\n')





# Converting the UTC timezone to a loca time zone

# First let's print the availabe time zone in pytz package


#for tz in pytz.all_timezones:
#       
#       print(tz,'\n')


date_local_time_zone = date_utc_now.astimezone(pytz.timezone('Europe/Paris'))


print('Converted UTC to local time zone of Europe/Paris is', \
      date_local_time_zone,'\n')


# Let's see how to convert some naive time into a UTC one

# First we cerate some naive data


date_now = datetime.datetime.now() # this is a naive date

print('the naive date is:',date_now ,'\n')

local_time_zone = pytz.timezone('Europe/Paris')

       
date_now_converted_utc = local_time_zone.localize(date_now )

print('Converted Naive date is:',date_now_converted_utc,'\n')








