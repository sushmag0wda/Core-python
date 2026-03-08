#🐍 Python Object-Oriented Programming Notes
'''
1️⃣ Object-Oriented Programming (OOP) Basics
✅ Class and Object

Class → Blueprint

1️⃣ General Rules for Classes
✅ Case Sensitivity

Python is a case-sensitive language.
When defining a class, we typically use Uppercase for the first letter of the class name.

Example:

'''
class Student:
    pass
'''
✅ Syntax

A class definition always ends with a colon (:).
'''
class MyClass:
    pass
'''
✅ Objects

You can create n number of objects from a single class.

Objects are instances of a class.

Example:
'''
class Student:
    pass

s1 = Student()
s2 = Student()
s3 = Student()
'''
✅ Programs

You can create n number of different classes within a single program.

Example:'''
class Student:
    pass
class Car:
    pass
class Fan:
    pass
'''  

Object → Instance of a class

Example:'''
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

c1 = Car("BMW", "Black")

print(c1.brand)   # BMW
print(c1.color)   # Black
'''
✅ __init__ Method

Constructor method
Runs automatically when object is created
Used to initialize object attributes
'''
def __init__(self, brand, color):
    self.brand = brand
    self.color = color
'''
✅ Object Identity

Every object has a unique memory address.

🔹 id() Function
Returns the unique identity (memory address).
'''
a = 10
print(id(a))

'''
Checks whether two variables point to the same object.
'''
a = 10 
b = 10

print(a is b)   # True (usually for small integers)
'''
⚠ Note: If you rerun the program, memory is reallocated, so IDs may change.



Object Creation Process (Classifying)

When you create an object:

f1 = Fan()

The Python Virtual Machine (PVM) follows a three-step process:

✅ Step 1: Memory Allocation
The PVM allocates a separate block of memory in the Heap.
The object is given a unique memory address (example: 1000).

✅ Step 2: Initialization
The PVM searches for the __init__ method (constructor).
It allocates memory for instance variables.
It assigns values to those variables.

✅ Step 3: Reference Assignment
The memory address of the object is stored in a reference variable.
Example: f1 stores the address (e.g., 1000).

👉 Internally:

Fan Object → Address 1000 (Heap)
f1 → 1000 (Stored in Stack)


'''