'''Decorators in Python 

A decorator is a function that wraps another function to extend its behavior without modifying the 
original function.
It works using functions as arguments and closures.

✅ Basic Idea of Decorators

In Python:

A function can be passed as an argument
A function can return another function
Decorators use these two features.'''

def decorator(func):

    def wrapper():
        print("Something before the function")
        func()
        print("Something after the function")

    return wrapper

def say_hello():
    print("Hello")

say_hello = decorator(say_hello)

say_hello()

'''
Actual Execution Graph
say_hello()
     │
     ▼
 wrapper()
     │
     ├── print("Something before the function")
     │
     ├── func()  ─────► say_hello()
     │                     │
     │                     ▼
     │               print("Hello")
     │
     └── print("Something after the function")
'''

'''
Step-by-Step Execution
Step 1
say_hello = decorator(say_hello)

say_hello function is passed to decorator

decorator returns wrapper

Now say_hello refers to wrapper function

Step 2
say_hello()

Now Python actually runs:

wrapper()

Inside wrapper:

Print Something before the function

Call original function

Print Something after the function

Output
Something before the function
Hello
Something after the function
'''

'''
✅Using @ Decorator Syntax

Python provides a short syntax using @.

Program'''
def decorator(func):

    def wrapper():
        print("Before function")
        func()
        print("After function")

    return wrapper


@decorator
def greet():
    print("Good Morning")
greet()

'''
What @decorator Means

This line

@decorator
def greet():

is the same as writing:

greet = decorator(greet)

Output
Before function
Good Morning
After function'''

#Decorator with Arguments
def decorator(func):

    def wrapper(a, b):
        print("Before execution")
        func(a, b)
        print("After execution")

    return wrapper


@decorator
def add(x, y):
    print(x + y)


add(5, 3)
'''Output
Before execution
8
After execution'''