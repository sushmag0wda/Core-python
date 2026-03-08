'''
🐍 Python Fundamentals – Memory, Variables & Operators

1️⃣ Data Handling & Memory Architecture
✅ Python Treats Everything as an Object

In Python, everything is an object.

When you write:

a = 10

Python:

Creates an integer object (10) in memory (Heap).

Stores its address in the variable a.

So a variable does not store the value directly — it stores a reference to the object.

💻 Data Flow in a System
🔹 Input Sources
Internet
Databases
Files
Keyboard

🔹 Hard Disk (HD)
Stores permanent files (images, videos, programs).

🔹 RAM
Stores temporary data.
Stores Python bytecode.
Objects are created in the Heap area of RAM.

🔹 Microprocessor (CPU)
Processes instructions from RAM.

🔎 Key Difference: Python vs C
🔸 In C
int a;
a = 10;

You must declare the type first.
Memory size is fixed.
Can cause overflow.

🔸 In Python
a = 10
a = "Hello"

No type declaration required.
Type is decided at runtime.
Called Dynamic Typing.

2️⃣ Features of Python
✅ Dynamic Data Sizing

In older languages:

16-bit integer → maximum 65,535.

Overflow error if limit exceeded.

In Python:

x = 999999999999999999999999999999999999
print(x)

✔ Python automatically increases memory.
✔ No overflow for integers.

✅ Variable Assignment Requirement

You must assign a value before using a variable.

❌ Wrong:

print(a)   # NameError

✔ Correct:

a = 10
print(a)

3️⃣ Rules for Naming Variables (Identifiers)

Follow these rules:

✅ Must Start With:
Letter (A-Z, a-z)
Underscore (_)

name = "Ram"
_age = 21


❌ Cannot Start With Number
1name = "Ram"   # Invalid
❌ Cannot Use Keywords
def = 10   # Invalid
❌ No Spaces
my name = "Ram"   # Invalid

✔ Correct:
my_name = "Ram"

❌ No Special Symbols
price$ = 100   # Invalid

✔ Only underscore (_) allowed.

3️⃣ Data Types & Input Handling
'''
#✅ input() Always Returns String
a = input("Enter number: ")
print(type(a))   # <class 'str'>
#✅ String Concatenation vs Addition
a = "10"
b = "20"

print(a + b)   # 1020 (concatenation)
#✅ Type Casting for Math
a = int("10")
b = int("20")

res = a + b
print(res)   # 30

#Or directly:

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(a + b)
