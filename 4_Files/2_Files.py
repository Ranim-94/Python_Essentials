



'''
In this demo, we will see a method to how to read a large file

without loading it entirely once inside the memory

This work with large file
'''

with open('test.txt','r') as file:
       
       # we will specify how many characters we want to read
       
       size_to_read = 10 # 10 characters
       
              # we can pass to the read method as 
              # argument the number of chracter we want to read
       f_contents = file.read(size_to_read)
       
       # printing the postion we are in after reading
       # the first chunk
       
       print('Position after reading the first chunk is:',file.tell(),'\n')
       
       
       while len(f_contents) > 0:
              
              print(f_contents,end = '')
              
              # increasing the while loop 
              
              f_contents = file.read(size_to_read)
              
              '''
              When we reach the end of the file
              the read() method will return an empty 
              string, so the condition of the 
              while loop will be false, and 
              we will stop reading
              '''
              
              