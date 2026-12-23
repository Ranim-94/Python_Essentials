

import csv


# using a context manager

with open('names.csv','r') as csv_file:
       
       csv_reader = csv.reader(csv_file)
       
       '''
       
       1) csv.reader() method will think by default that the delimeter used
              is a comma 
              
              If another is delmiter is used, make sure to specify it 
              as argument, otheriwse if use the wrong delmiter 
              (, instead of tabs for example), we won't get the values
              splitted correctly (we will get 1 value instead)
       
       2) csv_reader is a variable we have create it
       
       csv_reader is a object in memory, we need to loop over it
       
       to access the records in it.
       '''
       
       # looping
       
       for line in csv_reader:
              
              print(line)
              
              '''
              line will be a list of values
                     ['first name','last name','email']
              '''
              
              
