'''
🐍 Python OOP – Object Creation & Memory Management Notes

2️⃣ Organization of RAM in Python

Python programs use different memory segments:

Segment	            Content Description

Code Segment -      Stores executable program code
Static Segment -    Holds class/static variables (shared across instances)
Stack - Stores      local variables, reference variables, activation records
Heap -              Stores objects and their instance variables


✅ Example 1: The Fan Class

This example demonstrates object initialization and access.
'''
class Fan:
    def __init__(self, brand, color, cost, num_blades):
        self.brand = brand
        self.color = color
        self.cost = cost
        self.numOfBlades = num_blades

    def rotate(self):
        print("Fan is rotating")


# Object Creation
f1 = Fan("Usha", "Black", 1500, 3)

print(f1.brand)   # Output: Usha
f1.rotate()       # Output: Fan is rotating
'''
🧠 Memory Note

f1 is a reference variable stored in the Stack.

It points to an object stored in the Heap.

The object contains brand, color, cost, and numOfBlades.


✅ Example 2: Object Modification (Hero Class)

This example demonstrates:
Updating existing attributes
Adding new attributes dynamically
Multiple reference variables

📌 Complete Program
'''
class Hero:

    def __init__(self, name, age):
        self.name = name
        self.age = age
# Object Creation
h1 = Hero("Rajinikanth", 47)
print("Before Modification:")
print("Name:", h1.name)
print("Age:", h1.age)
# 🔹 Updating Existing Attribute
h1.age = 48   # Overwrites value in Heap memory
# 🔹 Adding New Attribute Dynamically
h1.mob = 1234
print("\nAfter Modification:")
print("Name:", h1.name)
print("Age:", h1.age)
print("Mobile:", h1.mob)
# 🔹 Multiple References
h2 = h1
h3 = h2
print("\nAccessing Through Multiple References:")
print("h2 Name:", h2.name)
print("h3 Age:", h3.age)
# Changing value using h2
h2.age = 50
print("\nAfter Changing Age Using h2:")
print("h1 Age:", h1.age)
print("h2 Age:", h2.age)
print("h3 Age:", h3.age)

'''
🧠 Memory Explanation

After:

h2 = h1
h3 = h2

Memory structure becomes:

Stack:
h1 → 1000
h2 → 1000
h3 → 1000

Heap:
Hero Object at address 1000

✔ All reference variables point to the same object.
✔ Changing through one reference affects all others.

4️⃣ Key Terminology
🔹 self

Refers to the current instance of the class.
Used to access instance variables and methods.

Example:

self.brand = "Usha"

🔹 __init__

The constructor method.
Runs automatically when a new object is created.
Used to initialize object attributes.

🔹 Reference Variable

A variable like f1, h1, or s1.
It does not store the object itself.
It stores the memory address of the object.

📌 Final Summary

When an object is created:

1️⃣ Memory is allocated in the Heap
2️⃣ __init__ initializes the object
3️⃣ The reference variable stores the address in the Stack

Memory Management & Interning

Python reuses memory for:

Small integers

Some strings

Example:
'''
a = 10
b = 10
d = 20

print(a is b)   # True (same memory)
print(a is d)   # False (different value)
'''
✔ This saves memory
✔ Called Interning
'''
# Integer Interning (Memory Concept)

a = 10
b = 10
c = 10

print(id(a), id(b), id(c))   # Same ID (small integers cached)

d = 20
e = 20
f = 20

print(id(d), id(e), id(f))   # Same ID

print(a is b)   # True
print(b is c)   # True
print(c is f)   # False (different values)
print(d is f)   # True

#👉 Python caches small integers (usually -5 to 256).