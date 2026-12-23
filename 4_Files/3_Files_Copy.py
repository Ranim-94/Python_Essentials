


'''
In this demo, we will copy the content of test.txt

to a new file named test_new.txt
'''


with open('test.txt','r') as read_file:
       
       # read_file: file we will read from
       
       with open('test_new.txt','w') as write_file:
              
              # In python, we can iterate over files
              
              for line in read_file:
                     
                     write_file.write(line)