



import csv


'''
In this file, we will try to write the content of the original
CSV file (names.csv) to a new csv file, using - as a delimeter

'''


# using a context manager

with open('names.csv','r') as csv_file:
       
       csv_reader = csv.reader(csv_file)
       
       # using a new context manager for writing
       with open('new_names.csv','w') as new_file:
              
              csv_writer = csv.writer(new_file, delimiter = '-')
              
              '''
              If we value in a line contains - (like emails)
              the csv.writer will automatically put this value between double
              quotation, so we know that this value is 1 value
              
              '''
              
              for line in csv_reader:
                     csv_writer.writerow(line)
                     
              
              
       
       