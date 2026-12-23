

'''

In this file we see 

       - how to construct a generator
       
       - compare it to a list and see the differnces
              - unlike list which hold entire value in the memory,
              generator are the opposite


Points to remember:
       
       - to construct a generator, we use the key word yeild
       
       - Generators don't hold entire values in the memory, otherwise
       they yiedl each value at a time

'''


def main():
       
       my_nums = [1,2,3,4]
       
       output_list = square_number(num_list = my_nums)
       
       print('Input list is:',my_nums,'\n')
       
       print('Output list is:',output_list,'\n')
       
       # using generator
       
       output_list_gen = square_number_gen(num_list = my_nums)
       
       print('output_list_gen:',output_list_gen,'\n')
       # output: square_number_gen at 0x000002A1F0006660> 
       '''
       Notice that this output is not some sqaure number anymore,
       
       it is just a generator
       
       The reason is that generators don't hold entire values in the memory,
        
       they yiedl one result at each time
       '''
       
       print('First element in output_list_gen:',next(output_list_gen),'\n')
       
       print(next(output_list_gen))

       '''
       We can also create a generator using list comprehension
       
       using () instead of [] when we did for list comprehension
       '''
       
       # Example of generator by comprehension
       
       my_sqaured_nums = (x*x for x in [2,4,6,6,4])
       
       print('- my_sqaured_nums using generator by comprehension:', 
             my_sqaured_nums,'\n')
       
       
       # we can also iterate over a generator
       
       print('Looping over my_sqaured_nums generator: \n')
       
       for items in my_sqaured_nums:
              
              print('-',items,'\n')


def square_number(num_list):
       
       '''
       This is a normal fuuction implementation
       which return a list
       '''
       
       result = []
       
       
       for item in num_list:
              
              result.append(item * item)
              
       return result

# Implementing the function using generator

def square_number_gen(num_list):
       
       # We eleminated the result list
       
       for item in num_list:
              
              yield(item * item)
              
       # No return value as before
       
       '''
       Generaot don't hold all value in the memory
       
       It will return 1 value at a time
       '''


main()


