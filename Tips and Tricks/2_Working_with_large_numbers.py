


'''
In this file, we see how we can use separators with large numbers

to make the code more easier to read
'''

num1 = 1000000000

num2 = 10000023200000


print('num1 + num2  without sepearator is :',num1 + num2,'\n')


'''
To make the output more readable , we can use some kind of separator

In paper, we use ',' but in python we can't do that with numbers

However, we can use _ without affecting the result
'''

num1 = 1_000_000_000 

'''
I use _ every 3 digit
'''

num2 = 10_000_023_200_000


print('num1 + num2  with _ sepearator is :',num1 + num2,'\n')

'''
Now you will notice that the output is still not very readble

To make the output more readble, we can use string fromatting
'''

total = num1 + num2



print('total using f-string formatting is :',f'{total:,}','\n')

'''
In f string formating:
       - {} are the palce holder
       - we put the variable name, that is total
       - after the variable name, we use : and we specify the separator
     
'''




