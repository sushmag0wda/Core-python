#Types of Variables

'''
Global Variable
Local Variable
Nonlocal Variable
Static Variable
Instance Variable'''

# Global Variable

# Declared outside all functions.

a = 10  # global

def fun():
    print(a)

fun()

# Local Variable

# Declared inside a function.

def fun():
    b = 20  # local
    print(b)

fun()

# Nonlocal Variable

# Used inside nested functions to modify enclosing variable.

# Example Without nonlocal
def fun1():
    a = 10
    
    def fun2():
        a = 100  # new local variable
        print(a)
    
    fun2()
    print(a)

fun1()

'''Output:

100
10'''
#Example With nonlocal
def fun1():
    a = 10
    
    def fun2():
        nonlocal a #connverting the local variable a to nonlocal variable so that it can be accessed and modified inside fun2
        a = 100
        print(a)
    
    fun2()
    print(a)

fun1()

'''Output:

100
100'''

#Static and Instance Variables (Class Variables)
class Demo:
    x = 22  # static variable
    
    def __init__(self):
        self.y = 33  # instance variable
        self.z = 44  # instance variable
    
    def display(self):
        print(self.y)
        print(self.z)

D = Demo()
print(Demo.x)
D.display()