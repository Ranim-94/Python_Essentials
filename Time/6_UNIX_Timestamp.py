


'''
Working with UNIX timestamp

Unix timestamp: it is a number of a seconds counted since Jan 1 1970.

The date Jam1 1970 is referred to as epoch

'''

import datetime


date_now = datetime.datetime.now()


print('datetime.now():',date_now,'\n')


# Convert the date into a UNIX timestamp

unix_timestamp = date_now.timestamp()


print('The equivalent unix time stamp:',unix_timestamp,'s \n')


'''
Doing the backward direction: converting the unixtimestamp 
into an naive object date
'''

date_from_unix_timestamp = datetime.datetime.fromtimestamp(unix_timestamp)


print('Unix time stamp conveterted:',date_from_unix_timestamp,'\n')

