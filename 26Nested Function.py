'''Nested Function
🔹 Definition

A function defined inside another function is called a nested function.

🔹 Syntax'''
def outer_function():
    
    def inner_function():
        pass
    
    inner_function()

outer_function()

#🔹 Example
def outer_function():
    print("This is outer function")
    
    def inner_function():
        print("This is inner function")
    
    inner_function()

outer_function()

'''Output:

This is outer function
This is inner function

⚠ Inner function cannot be called outside.'''