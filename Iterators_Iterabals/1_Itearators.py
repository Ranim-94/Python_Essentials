



'''
Take a list for example:
       - a list is a iterabale
       
       - but it is not an itearator
       
       
An object is said to be iterable if we can do loop over it

In python, not only list are iterable, but also strings, file, tuple,...
       
       - An iterable has the special method __iter__
       
       - If we run __iter__ on an object, it will return an iterator obeject
              for us


An ietrator is an object that remember its current state so it knows the next iteration
       - iterator object has the special method __next()__
       
Now iterator object are iterable but the reverese is not always true

       - iterator --> ietrable (True)
       
       - iterable --> ietrator (Not always true)
'''

# Example

number_list = [1,2,3]


# the retunred value of iter will be iterator object

'''
since the number_list is iterable , so the number_iterable will be ietrator

and iterable 
'''
number_iterable = iter(number_list)

'''
The number_iterable here has 2 methods:
       - next so it knows the next iteration when doing a loop
       
       - also it has __iter__ , but this __iter__ will return self (instance
       of the object)
       - an example of this is done when implementing the MyRange class
'''

# an iterable object we can run on it the 

print(next(number_iterable)) # 1

# If we use again next, it will print 2

print(next(number_iterable)) # 2







