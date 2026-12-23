# Python Programming — Interview Preparation Notes
> Repository: `Python_Demo/` — covers functions, OOP, data structures, comprehensions, iterators, exceptions, and more.

---

## Table of Contents

- [Python Programming — Interview Preparation Notes](#python-programming--interview-preparation-notes)
  - [Table of Contents](#table-of-contents)
  - [Functions](#functions)
    - [Default Arguments](#default-arguments)
    - [Mutable Default Argument Trap](#mutable-default-argument-trap)
  - [First Class Functions](#first-class-functions)
    - [Closures](#closures)
    - [Decorators](#decorators)
  - [Data Structures](#data-structures)
    - [Lists](#lists)
    - [List Slicing](#list-slicing)
    - [Tuples](#tuples)
    - [Sets](#sets)
    - [Dictionaries](#dictionaries)
  - [Comprehensions](#comprehensions)
    - [List Comprehension](#list-comprehension)
    - [Dictionary Comprehension](#dictionary-comprehension)
  - [OOP — Classes](#oop--classes)
    - [Instance vs Class Attributes](#instance-vs-class-attributes)
    - [Dunder Methods](#dunder-methods)
  - [Inheritance and Polymorphism](#inheritance-and-polymorphism)
  - [Iterators and Generators](#iterators-and-generators)
  - [Exception Handling](#exception-handling)
    - [Raising Custom Exceptions](#raising-custom-exceptions)
  - [Context Managers](#context-managers)
    - [Custom Context Manager](#custom-context-manager)
  - [Strings and F-strings](#strings-and-f-strings)
  - [Regular Expressions](#regular-expressions)

---

## Functions

```python
def increment(n):
    n = n + 1
    return n

x = 1
x = increment(x)
print(x)   # -> 2
```

### Default Arguments

If no argument is passed, the default value is used.

```python
def perimeter_area_rect(length=1, width=1):
    per  = 2 * (length + width)
    area = length * width
    return per, area

# Using defaults
per, area = perimeter_area_rect()        # -> 4, 1

# Passing values
per, area = perimeter_area_rect(3, 4)    # -> 14, 12
```

### Mutable Default Argument Trap

Never use a mutable object (list, dict) as a default argument — it is created **once** and shared across all calls.

```python
# WRONG — list is shared between calls
def add_item(item, my_list=[]):
    my_list.append(item)
    return my_list

print(add_item(1))   # -> [1]
print(add_item(2))   # -> [1, 2]  <- unexpected!

# CORRECT — use None as sentinel, create fresh list each call
def add_item(item, my_list=None):
    if my_list is None:
        my_list = []
    my_list.append(item)
    return my_list
```

---

## First Class Functions

In Python, functions are **first class objects** — they can be assigned to variables, passed as arguments, or returned from other functions.

```python
def square(x):
    return x * x

# Assign function to a variable (no () = not executing yet)
f = square
print(f(5))    # -> 25

# Pass function as argument
def my_map(func, lst):
    result = []
    for i in lst:
        result.append(func(i))
    return result

print(my_map(square, [1, 2, 3, 4]))   # -> [1, 4, 9, 16]
```

### Closures

A closure is an **inner function** that remembers variables from its enclosing scope, even after the outer function has finished executing. Those remembered variables are called **free variables**.

```python
def outer_function():
    message = 'Hi'              # free variable

    def inner_function():
        print(message)          # remembers 'message' from outer scope

    return inner_function       # return unexecuted

my_func = outer_function()      # outer_function finishes — but message is kept
my_func()                       # -> Hi  (closure remembered it)
```

### Decorators

A decorator is a function that:
- accepts a function as argument
- adds functionality **without modifying** the original function's source code
- returns a new function

```python
def decorator_function(original_function):
    def wrapper_function():
        print(f'wrapper ran before {original_function.__name__}')
        return original_function()
    return wrapper_function

# Manual usage
def display():
    print('display ran')

decorated = decorator_function(display)
decorated()
# -> wrapper ran before display
# -> display ran

# Syntactic sugar with @
@decorator_function
def display():
    print('display ran')

display()   # same result
```

---

## Data Structures

### Lists

Lists are **ordered**, **mutable**, and allow **mixed types**.

```python
nums = [1, 2, 4, 5, 6]

# Access
print(nums[0])        # -> 1

# Append (end)
nums.append(10)

# Insert at index
nums.insert(1, 99)    # -> [1, 99, 2, 4, 5, 6, 10]

# Remove
nums.remove(99)       # removes first occurrence of value

# Length
print(len(nums))

# Loop
for item in nums:
    print(item)
```

### List Slicing

Syntax: `list[start:end:step]` — `end` is **exclusive**.

```python
lst = [2, 3, 5, 7, 9, 1]

lst[2:4]    # -> [5, 7]       (index 2 up to, not including, 4)
lst[1:]     # -> [3, 5, 7, 9, 1]  (from index 1 to end)
lst[:3]     # -> [2, 3, 5]    (from start up to index 3)
lst[::2]    # -> [2, 5, 9]    (every 2nd element)
lst[::-1]   # -> [1, 9, 7, 5, 3, 2]  (reversed)
```

### Tuples

Tuples are **ordered** and **immutable** — used when data should not change.

```python
courses = ('History', 'Math', 'Chemistry', 'Physics')

print(courses[0])     # -> History

# Unpacking
a, b, c, d = courses

# courses[0] = 'Biology'  # TypeError: tuple object does not support item assignment
```

### Sets

Sets are **unordered**, store **no duplicates**, and are optimised for membership testing.

```python
courses     = {'History', 'Math', 'Chemistry', 'Physics'}
art_courses = {'History', 'Art', 'Design', 'Physics'}

# Membership test (very fast)
print('Math' in courses)                          # -> True

# Set operations
print(courses.intersection(art_courses))          # common elements
print(courses.difference(art_courses))            # in courses but not art_courses
print(courses.union(art_courses))                 # all elements (no duplicates)
```

### Dictionaries

Dictionaries are **key-value** stores. Keys must be **immutable** (string, int, tuple).

```python
student = {'name': 'John', 'age': 25, 'courses': ['Math', 'CompSci']}

# Access — two ways
print(student['age'])            # -> 25
print(student.get('age'))        # -> 25  (safe — returns None if key missing)
print(student.get('sport'))      # -> None  (no KeyError)

# Add / update
student['sport'] = 'Football'
student.update({'age': 26, 'hobby': 'Reading'})

# Delete
del student['hobby']

# Iterate
for key, value in student.items():
    print(key, '->', value)

# Keys / Values
print(student.keys())
print(student.values())
```

---

## Comprehensions

### List Comprehension

Syntax: `[expression for item in iterable if condition]`

```python
nums = [1, 2, 3, 4, 5]

# Copy a list
copy = [n for n in nums]

# Square each element
squares = [n * n for n in nums]         # -> [1, 4, 9, 16, 25]

# Filter — only even numbers
evens = [n for n in nums if n % 2 == 0] # -> [2, 4]

# Nested loop
pairs = [(x, y) for x in [1, 2] for y in [3, 4]]
# -> [(1,3), (1,4), (2,3), (2,4)]
```

### Dictionary Comprehension

```python
names = ['Bruce', 'Clark', 'Peter']
heros = ['Batman', 'Superman', 'Spiderman']

# zip pairs elements from two iterables into tuples
hero_dict = {name: hero for name, hero in zip(names, heros)}
# -> {'Bruce': 'Batman', 'Clark': 'Superman', 'Peter': 'Spiderman'}
```

---

## OOP — Classes

### Instance vs Class Attributes

- **Class attributes**: shared by all instances
- **Instance attributes**: specific to each instance, set in `__init__`

```python
class Employee:

    logo = 'Company Logo'     # class attribute — shared by all

    def __init__(self, first, last, age, salary):
        # instance attributes — unique per object
        self.first  = first
        self.last   = last
        self.age    = age
        self.salary = salary
        self.email  = f'{first}.{last}@company.com'

    def fullname(self):
        print(f'{self.first} {self.last}')

# Instantiate
emp1 = Employee('Ranim', 'Tom', 25, 60000)
emp2 = Employee('Karim', 'Tom', 21, 50000)

emp1.fullname()              # -> Ranim Tom

# Two ways to call a method
emp1.fullname()              # instance.method()
Employee.fullname(emp1)      # Class.method(instance)  — self = emp1

# Class attribute accessible from both
print(emp1.logo)             # -> Company Logo
print(emp2.logo)             # -> Company Logo
```

### Dunder Methods

Special methods surrounded by double underscores — called automatically by Python.

```python
class Employee:
    def __init__(self, first, last, salary):
        self.first  = first
        self.last   = last
        self.salary = salary

    def __str__(self):
        # called by print() and str()
        return f'{self.first} {self.last}'

    def __repr__(self):
        # unambiguous representation — for debugging
        return f"Employee('{self.first}', '{self.last}', {self.salary})"

    def __call__(self, hours):
        # called when instance is used as a function: emp1(40)
        print(f'{self.first} needs to work {hours} hours')

emp = Employee('Ranim', 'Tom', 60000)
print(emp)          # -> Ranim Tom          (calls __str__)
emp(40)             # -> Ranim needs to work 40 hours  (calls __call__)
```

---

## Inheritance and Polymorphism

```python
import math

class GeometricObject:
    def __init__(self, color='green', filled=True):
        self.__color  = color
        self.__filled = filled

    def getColor(self):   return self.__color
    def isFilled(self):   return self.__filled

    def __str__(self):
        return f'color: {self.__color}, filled: {self.__filled}'


class Circle(GeometricObject):

    def __init__(self, radius):
        super().__init__()          # call parent __init__
        self.__radius = radius

    def getArea(self):      return math.pi * self.__radius ** 2
    def getPerimeter(self): return 2 * math.pi * self.__radius

    def __str__(self):
        # override parent __str__ and extend it
        return super().__str__() + f', radius: {self.__radius}'


c = Circle(5)
print(c)            # -> color: green, filled: True, radius: 5
print(c.getArea())  # -> 78.53...
```

**Polymorphism** — different classes sharing the same method name; Python calls the correct one at runtime:

```python
shapes = [Circle(3), Circle(7)]
for s in shapes:
    print(s.getArea())   # each object calls its own getArea()
```

---

## Iterators and Generators

**Iterator**: an object implementing `__iter__()` and `__next__()`.

```python
class MyRange:
    def __init__(self, start, end):
        self.value = start
        self.end   = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.value >= self.end:
            raise StopIteration
        current = self.value
        self.value += 1
        return current

for n in MyRange(1, 4):
    print(n)    # -> 1  2  3
```

**Generator**: a simpler way to create an iterator using `yield`. Produces one value at a time — **memory efficient**.

```python
def my_range_gen(start, end):
    current = start
    while current < end:
        yield current       # pauses here, resumes on next()
        current += 1

for n in my_range_gen(1, 4):
    print(n)    # -> 1  2  3

# Generator expression (like list comprehension but lazy)
gen = (x * x for x in range(5))   # no [] — produces values on demand
```

> **Key difference**: a list stores all values in memory at once; a generator computes one value at a time → much more efficient for large data.

---

## Exception Handling

```python
# Basic try/except
try:
    n1 = int(input('Enter number 1: '))
    n2 = int(input('Enter number 2: '))
    result = n1 / n2
except ValueError:
    print('Error: please enter a valid integer')
except ZeroDivisionError:
    print('Error: cannot divide by zero')
except Exception as e:
    print(f'Unexpected error: {e}')   # catch-all
else:
    print(f'Result = {result}')       # runs only if no exception
finally:
    print('This always runs')         # cleanup — always executes
```

### Raising Custom Exceptions

```python
try:
    a = 5
    if a == 5:
        raise ValueError('a must not be 5')
except ValueError as e:
    print(f'Caught: {e}')   # -> Caught: a must not be 5
```

> Use specific exception types (e.g. `ValueError`, `FileNotFoundError`) rather than bare `except:` — it makes debugging easier.

---

## Context Managers

The `with` statement guarantees that a resource is **cleaned up** (e.g. file closed) even if an exception occurs — no need to call `close()` manually.

```python
# Without context manager — must remember to close
f = open('sample.txt', 'w')
f.write('Hello')
f.close()

# With context manager — closes automatically
with open('sample.txt', 'w') as f:
    f.write('Hello')
# file is closed here regardless of exceptions
```

### Custom Context Manager

```python
from contextlib import contextmanager

@contextmanager
def managed_resource():
    print('setup')
    yield              # code inside 'with' block runs here
    print('teardown')  # always runs on exit

with managed_resource():
    print('using resource')
# -> setup
# -> using resource
# -> teardown
```

---

## Strings and F-strings

```python
s = 'Hello World'

# Common methods
print(s.lower())          # -> hello world
print(s.upper())          # -> HELLO WORLD
print(s.split(' '))       # -> ['Hello', 'World']
print(s.replace('World', 'Python'))  # -> Hello Python
print(s.find('World'))    # -> 6  (index of first match)
print('World' in s)       # -> True

# .format()
name = 'Ranim'
sentence = 'My name is {}'.format(name)

# f-strings (Python 3.6+) — cleaner and faster
sentence = f'My name is {name}'

# With dictionary
person = {'name': 'Jenn', 'age': 23}
sentence = f"My name is {person['name']} and I am {person['age']} years old"

# Formatting numbers
pi = 3.14159
print(f'{pi:.2f}')        # -> 3.14   (2 decimal places)
print(f'{1000000:,}')     # -> 1,000,000
```

---

## Regular Expressions

```python
import re

text = """
321-555-4321
123.555.1234
800-555-1234
Mr. Schafer
Mr Smith
Ms Davis
"""

# compile() creates a reusable pattern object
pattern = re.compile(r'abc')
matches = pattern.finditer(text)   # returns iterator of Match objects
for m in matches:
    print(m.span(), m.group())     # span = (start, end) index

# Phone number pattern
pattern = re.compile(r'\d{3}[-. ]\d{3}[-. ]\d{4}')
for m in pattern.finditer(text):
    print(m.group())
# -> 321-555-4321
# -> 123.555.1234
# -> 800-555-1234

# Common patterns
# \d  digit         \D  non-digit
# \w  word char     \W  non-word
# \s  whitespace    \S  non-whitespace
# .   any char      ^   start    $  end
# *   0 or more     +  1 or more   ?  0 or 1
# {3} exactly 3     [abc]  char class
```

| Function | Returns |
|---|---|
| `re.finditer(pat, text)` | Iterator of Match objects |
| `re.findall(pat, text)` | List of matching strings |
| `re.search(pat, text)` | First match (or None) |
| `re.match(pat, text)` | Match at start of string only |
| `re.sub(pat, repl, text)` | Replace matches |
