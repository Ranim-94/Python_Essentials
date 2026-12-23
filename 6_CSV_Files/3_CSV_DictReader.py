

import csv


'''
Another way we can read CSV files is through the DictReader class

'''


# using a context manager

with open('names.csv','r') as csv_file:
       
       csv_reader = csv.DictReader(csv_file)
       
       
       # printing the content using the DictReader()
       for line in csv_reader:
              print(line)
              
              '''
              line will be an ordered dictionary
              
              the benifit of this is that now we can make the code
              more redable
              '''
       
       print()
       
       print('Printing Emails:')
       
       
       #csv_reader = csv.DictReader(csv_file)
       
       for raw in csv_reader:
   
              print(raw['email'])
              
              '''
              - using the dictionary key make the code more readable
              
              - now we knwo that we printing mails
              
              - in csv.reader, we would rather need to use the index
              like this: print(line[2])
                     - we can't know directly that index 2 refers to mails
                     unless we go to the CSV file and open it to see
              
              
              '''
       
       
              
                     