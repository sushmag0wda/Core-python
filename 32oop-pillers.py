'''
Python Programming Paradigms & OOP Notes
1. Overview of Programming Paradigms

Python supports multiple programming styles.

1️⃣ Scripting

Python can be used as a scripting language to automate tasks and run programs quickly.

Example:

print("Hello World")

2️⃣ Functional Programming

Functional programming focuses on using functions as first-class objects.

Important concepts:

Lambda functions
Filter
Map
Nested functions
Closures
Decorators

Example (Lambda):

square = lambda x: x*x
print(square(5))

3️⃣ OOPA (Object Oriented Programming Approach)

OOP focuses on objects.

An Object contains two things:

| Component      | Meaning                            |
| -------------- | ---------------------------------- |
| **Properties** | Data / Variables (int, str, float) |
| **Behaviour**  | Methods / Functions                |

Example:

class Student:
    def __init__(self,name):
        self.name = name

    def display(self):
        print(self.name)

s1 = Student("Rama")
s1.display()
2. The Pillars of Python OOP

Python OOP mainly uses three pillars.
I. Encapsulation
II. Inheritance
III. Inheritance
'''

# I. Encapsulation
'''
Definition

Encapsulation means binding data and methods together inside a class.

It also provides controlled access to data.

Data Hiding

Python uses naming conventions:

| Symbol       | Access Type |
| ------------ | ----------- |
| `__variable` | Private     |
| `_variable`  | Protected   |
| `variable`   | Public      |


Example:
'''
class Demo:
    def __init__(self):
        self.__x = 10

'''__x is private and cannot be accessed directly outside the class.

Getter and Setter

Getter → used to read data
Setter → used to update data

These methods control how data is accessed.'''

#II. Inheritance
'''
Definition

Inheritance allows a child class to use properties and methods of a parent class.

It helps in code reuse and adding new features.

Example hierarchy from notes:

Machine
   ↓
MP
   ↓
Computer
   ↓
Laptop
   ↓
Tab
   ↓
MacBook

Example code:
'''
class Parent:
    def display(self):
        print("Parent class")

class Child(Parent):
    pass

c = Child()
c.display()

#III. Polymorphism
'''
Definition

Polymorphism means one object performing multiple actions.

One name → Many behaviors

Example:
'''
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

d = Dog()
c = Cat()

d.sound()
c.sound()

#Same method name sound() behaves differently.