


'''
In this demo, we will implement our own
range function to see how for loop work


When we use the built in range function (for i in range(object)):
       - the range function will call the iter method
              so it rturn an iterable object we can loop over
       
       - the looping is done via the method __next__()
'''


class MyRange:
       
       def __init__(self, start , end):
              
              self.value = start
              
              self.end = end
              
       
       def __iter__(self):
              '''
              This method will make the object iterable
              '''
              return self
       
       def __next__(self):
              
              if self.value >= self.end:
                     raise StopIteration
                     
              current = self.value
              
              self.value += 1
              
              return current
       
       
# Working with generators
              
'''
Geneartors are used to create easy to read iterators


Generator are ieterators where the __next__ and __iter__ are

created automatically , we don't need to create these methods
manuallu

Generator will give 1 result at a time
       - they will not store the whole resutl in the memory at once
       - it can be used to write more memory efficient programs
'''

def my_range_gen(start,end):
       
       current = start 
       
       while current < end:
              
              '''
              We use the keyword yield when we need to create
              generators
              '''
              yield current
              
              current += 1
              