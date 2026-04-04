#class and object in python
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

c1 = Car("BMW", "Black")

print(c1.brand)   # BMW
print(c1.color)   #




#high cohesion and low cohesion
# High Cohesion (Student)
# Everything inside describes a student’s data and actions.
class Student:
    # Properties
    name = "Rama"
    age = 21
    height = 5.8
    mob = 9988
    # Behaviors
    def eat():
        print("Student is eating")

    def study():
        print("Student is studying")

# Low Cohesion (Demo)
# This class contains random variables and functions with no clear relationship.
class Demo:
    a = 10
    b = 20
    c = 30
    def fun1():
        pass

    def fun2():
        pass

# Integer Interning (Memory Concept)
#👉 Python caches small integers (usually -5 to 256).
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

# FIZZBUZZ VARIANT
# -----------------------------------
for i in range(1, 21):

    if i % 3 == 0 and i % 5 == 0:
        print("PENTAGONSPACE")

    elif i % 3 == 0:
        print("PENTA-GON")

    elif i % 5 == 0:
        print("SPACE")

    else:
        print(i)
'''
🧠 Important Logic

✔ Always check multiple of both first
Because 15 is divisible by 3 and 5.

If you check 3 first, 15 will print PENTA-GON (wrong).

📌 Sample Output
1
2
PENTA-GON
4
SPACE
PENTA-GON
7
8
PENTA-GON
SPACE
11
PENTA-GON
13
14
PENTAGONSPACE'''

#Program to demonstrate Types of Methods in Python
#using ATM example

class ATM:

    # 1️⃣ No Parameter & No Return Value
    def check_status(self):
        print("ATM is working properly")

    # 2️⃣ No Parameter & Return Value
    def get_balance(self):
        return 5000

    # 3️⃣ Accept Parameter & No Return Value
    def send_sms(self, mobile_number):
        print("SMS sent to", mobile_number)

    # 4️⃣ Accept Parameter & Return Value
    def withdraw(self, amount):
        balance = 5000
        if amount <= balance:
            return "Please collect your cash"
        else:
            return "Insufficient balance"


# Creating object
atm1 = ATM()

# Calling methods

# 1️⃣ No parameter & No return
atm1.check_status()

# 2️⃣ No parameter & Return value
balance = atm1.get_balance()
print("Balance:", balance)

# 3️⃣ Accept parameter & No return
atm1.send_sms(9876543210)

# 4️⃣ Accept parameter & Return value
result = atm1.withdraw(2000)
print(result)



#Program to demonstrate Instance Variables in Python


class Demo:

    # 1️⃣ Instance variable inside constructor
    def __init__(self):
        self.x = 10
        self.a = 100

    # 2️⃣ Instance variable inside instance method
    def set_value(self):
        self.y = 20

    # Accessing instance variable inside class
    def display(self):
        print("Value of a:", self.a)


# Creating object
d1 = Demo()

# Accessing variable declared in constructor
print("x:", d1.x)

# Calling method to create variable y
d1.set_value()
print("y:", d1.y)

# Accessing variable inside class
d1.display()

# Accessing variable outside class
print("a:", d1.a)

# 3️⃣ Declaring instance variable outside class using object reference
d1.z = 30
print("z:", d1.z)

# -----------------------------------
# STATIC VARIABLE
# -----------------------------------
class Farmer:
    r = 2.5   # Static variable (shared by all objects)

    def __init__(self, p, t):
        self.p = p
        self.t = t

    def display(self):
        SI = (self.p * self.t * Farmer.r) / 100
        print("Simple Interest:", SI)

f1 = Farmer(100000, 2)
f2 = Farmer(500000, 3)

f1.display()
f2.display()

#slicing and indexing in string
s = "PYTHON"
print(s[0])   # P
print(s[3])   # H
print(s[0:4])    # PYTH
print(s[1:5])    # YTHO
print(s[::2])    # PTO
print(s[::-1])   # NOHTYP 🔁 Reversing a String

#arithemetic operations on string
a = "Rama"
b = "Sita"
print(a + b)   # RamaSita
print("Rama" * 3)   # RamaRamaRama

# -----------------------------------
# REMOVE SPACES FROM STRING
# -----------------------------------

s = input("Enter a string: ")
result = ""
for i in s:
    if i != " ":
        result += i
print("String without spaces:", result)

# -----------------------------------
# STRING SEARCH METHODS
# -----------------------------------

s = "if you think you can or you cant,you are right"
print(s.count("you"))    # 4 → Total occurrences
print("you" in s)       # True → Membership operator
print(s.find("you"))    # 3 → First occurrence index
print(s.index("you"))   # 3 → Same as find (error if not found)
print(s.rfind("you"))   # 33 → Last occurrence index

# -----------------------------------
# CHECK STRING CONTENT TYPE
# -----------------------------------

s = input("Enter a string: ")

if s.isalpha():
    print("Only alphabets")

elif s.isdigit():
    print("Only numbers")

elif s.isalnum():
    print("Alphabets + Numbers")

else:
    print("Contains special characters")

# -----------------------------------
# REVERSE STRING WITHOUT INBUILT
# -----------------------------------
s = input("Enter a string: ")
new = ""
for i in s:
    new = i + new     # Prepending
print("Reversed string:", new)

# -----------------------------------
# REMOVE DUPLICATE CHARACTERS
# -----------------------------------
s = input("Enter a string: ")
new = ""
for i in s:
    if i not in new:
        new = new + i
print("After removing duplicates:", new)

# -----------------------------------
# Find Unique and Duplicate Characters in a String
# -----------------------------------
s = "AAAABBCCDEFGGHHIIJK"

result = ""
duplicates = ""

for i in range(len(s)):
    if s[i] not in result:
        result += s[i]
    else:
        if s[i] not in duplicates:
            duplicates += s[i]

print("Unique:", result)
print("Duplicates:", duplicates)

# -----------------------------------
# REMOVE DUPLICATE WORDS using split
# -----------------------------------

s = input("Enter a sentence: ")
words = s.split()
new = ""
for i in words:
    if i not in new:
        new = new + i + " "

print("After removing duplicates:", new)

#string methods

#stip
str = "   Hello World   "
print(str.lstrip())   # "Hello World   "
print(str.rstrip())   # "   Hello World"
print(str.strip())    # "Hello World"

#split
str1="i am learning python"
res=str1.split()
print(res)  #['i', 'am', 'learning', 'python']
'''with custom delimeter like (,)'''

str2="apple,banana,grapes"
res=str2.split(",")
print(res)  #['apple', 'banana', 'grapes']
print(len(res))  #3

#replace
str3="rama is studing"
new = str3.replace("is", "was")
print(new)  # rama was studing


#string case conversions
'''
A=65
Z=90

a=97
z=122
'''
str=input("Enter a string: ")
newstr=""
ascii=0
for i in str:
    data=str[i]
    ascii=ord(data)
    if ascii>=65 and ascii<=90:
        newstr+=chr(ascii+32)
    elif ascii>=97 and ascii<=122:
        newstr+=chr(ascii-32)
    else:
        newstr+=data

#✅ Built-in Methods 
s = "Rama"

print(s.lower())     # rama
print(s.upper())     # RAMA
print(s.swapcase())  # rAMA

# STRING COMPARISON
#👉 Comparison is based on ASCII values.

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

if str1 > str2:
    print(str1, "is greater")

elif str2 > str1:
    print(str2, "is greater")

else:
    print("Both are equal")






