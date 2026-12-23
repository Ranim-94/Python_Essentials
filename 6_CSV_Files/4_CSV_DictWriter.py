
import csv


'''
We will try to write the content to a new file using the DictWriter

but we don't want to include the mails

'''


# using a context manager

with open('names.csv','r') as csv_file:
       
       csv_reader = csv.DictReader(csv_file)
       
       
        # using a new context manager for writing
       with open('new_names_2.csv','w') as new_file:
              
              field_names = ['first_name','last_name']
              
              # creating the csv_writer variable in which we will write in
              csv_writer = csv.DictWriter(new_file, fieldnames = field_names, 
                                          delimiter = '\t')
              
              # to write the header in the new file
              csv_writer.writeheader()
              
              # looping in the file we want to read from
              for line in csv_reader:
                     
                     del line['email'] # we don't want to include the mails
                     csv_writer.writerow(line)
                     
                     
                     
                     
                     