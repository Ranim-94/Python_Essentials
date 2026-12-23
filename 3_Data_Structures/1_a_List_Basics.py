

'''

 Lists are flexible in size in python:
 - they are 0 based index
- also they are class
- lists in python can be of mixed type and they are mutable


'''


from Functions import Basic_Functions as bf

# creating a list
list_1 = [1,2,4,5,6]

# slicing operation: [start:limit]
# remember as in for loops, the limit will not be reached

start = 2

end = 3

print(list_1[start:end+1])

print("\t First way of printing: loop with index variable \n")

for i in range(len(list_1)): # from 0 to len-1, which give correct indexing
       print(list_1[i],end = '')

print()
       
print("\t Second way of printing: loop without using index variable \n")


# Second Method: for each element

'''

This method will traverse the list sequentially only, so 1 by 1

We still to have to use range method if we want to traverse 

the list in different manner , like for example printing each 2 element

'''

for i in list_1:
       # for each element i in list_1, print it
       
       '''
       Be aware here that i is not a loop counter as before, but it is
       
       an item in list_1:
              --> i = list_1[index]
       '''
       
       print(i,end = '') 
       
       
print()

print("\t --------- Lists Methods ---------- \n")

# see section 10.2.10 page 320 for more example

element = 10

# add element in the end of the list_1
list_1.append(element) 

print("\t New list will be: \n")

for i in list_1:
       print(format(i,"<2d"),end = '')

print()

print(" ----------------- Inputting a List ----------------")       
       

'''

Sometimes it is more convenient to enter the data 
in one line separated by spaces. 
You can use the string’s split method 
to extract data from a line of input. For example, the following
code reads ten numbers separated by spaces from one line into a list.

Read numbers as a string from the console

s = input("Enter 10 numbers separated by spaces from one line: ")
items = s.split() # Extract items from the string
lst = [eval(x) for x in items] # Convert items to numbers


'''
       


print(" ---------- Creating a list using list comprehension ------- \n")

# see section 10.2.9 page 319

list_2 = [x for x in range(5)] # create elements from 0 to 4

print(" Elements in list_2 are: \n")

for i in list_2:
       print(format(i,"<2d"),end = '')

print()
print()
       
# Copying content from list_2 to list_1
       
list_1 = [] + list_2

print(" Copying list_2 to list_1, we get new list_1 contents are: \n")

bf.printing_lists(list_1)

#for i in list_1:
#       print(format(i,"<2d"),end = '')       



