"""
========================================================
PYTHON TUPLES – COMPLETE NOTES
========================================================

--------------------------------------------------------
1. TUPLE FEATURES
--------------------------------------------------------

• Heterogeneous
  Tuple can store different data types.

  Example:
  (10, 20.5, "Rama", True)

• Dynamic in content
  Different types of values can be stored.

• Insertion Order Preserved
  Elements remain in the same order.

• Duplicates Allowed
  Example:
  (10, 20, 10, 30)

• Immutable
  Elements cannot be modified after creation.


--------------------------------------------------------
2. SYNTAX
--------------------------------------------------------

tuple_name = tuple()

OR

tuple_name = (ele1, ele2, ele3)


Example

t1 = (10, 20, 10.0, "Rama")

print(type(t1))
Output → <class 'tuple'>

print(t1)
Output → (10, 20, 10.0, "Rama")

print(len(t1))
Output → 4


--------------------------------------------------------
3. SINGLE ELEMENT TUPLE
--------------------------------------------------------

Example 1

t2 = (10)

print(t2)
Output → 10

print(type(t2))
Output → <class 'int'>

Explanation:
Without comma it becomes an integer.


Example 2

t3 = (10,)

print(t3)
Output → (10,)

print(type(t3))
Output → <class 'tuple'>


--------------------------------------------------------
4. INDEXING & SLICING
--------------------------------------------------------

t = (10, 20, 30, 40, 50, 60)

Index Table

Index:        0   1   2   3   4   5
Value:       10  20  30  40  50  60

Negative Index

Index:       -6  -5  -4  -3  -2  -1


Examples

print(t)
Output → (10, 20, 30, 40, 50, 60)

print(len(t))
Output → 6

print(t[3])
Output → 40

print(t[0])
Output → 10

print(t[0:3])
Output → (10, 20, 30)

print(t[::-1])
Output → (60, 50, 40, 30, 20, 10)


--------------------------------------------------------
5. REVERSE SLICING
--------------------------------------------------------

print(t[2:5:-1])
Output → ()
Reason:
Start < Stop with negative step so no output.

print(t[5:2:-1])
Output → (60, 50, 40)

print(t[-1:-7:-1])
Output → (60, 50, 40, 30, 20, 10)

print(t[-2:-1])
Output → (50,)

print(t[-2:-1:-1])
Output → ()


--------------------------------------------------------
6. NESTED TUPLE
--------------------------------------------------------

t = (10, 20, 30, (1.1, 1.2, 1.3, (11.1, 11.2)))

print(t)
Output
(10, 20, 30, (1.1, 1.2, 1.3, (11.1, 11.2)))

print(len(t))
Output → 4


1D ACCESS

print(t[2])
Output → 30


2D ACCESS

print(t[3][2])
Output → 1.3


print(t[3][3])
Output → (11.1, 11.2)


3D ACCESS

print(t[3][3][1])
Output → 11.2


--------------------------------------------------------
7. INSERTION & DELETION IN TUPLE
--------------------------------------------------------

Tuples are IMMUTABLE.

But we can create a new tuple using slicing.


Insertion Example

t = (10, 20, 30, 40, 50)

t = t[:2] + (25,) + t[2:]

print(t)

Output
(10, 20, 25, 30, 40, 50)

'''
tracing:
1. t[:2] → (10, 20)
2. (25,) → (25,)
3. t[2:] → (30, 40, 50)
4. Concatenation → (10, 20) + (25,) + (30, 40, 50)
 → (10, 20, 25, 30, 40, 50)
'''

Deletion Example

t = t[:4] + t[5:]

print(t)

Output
(10, 20, 25, 30, 50)
'''
Tracing:
1. t[:4] → (10, 20, 25, 30)
2. t[5:] → (50,)
3. Concatenation → (10, 20, 25, 30) + (50,)
 → (10, 20, 25, 30, 50)
'''
#packing and unpacking of tuples
#process of bundling multiple values into single variable is called packing
#process of unbundling the values of a tuple into multiple variables is called unpacking
'''student_info=("rama",[50,100,70])
name,marks=student_info
print(name)#op-rama
print(marks) #op-[50, 100, 70]'''

'''a=(10,20,30,("python","java",(99.8,98.7)),40,50,60)
print(a)
print(len(a))#op-7
print(a[6])#op-60
print(a[3][0])#op-python
print(a[3][2][1])#op-98.7
print(a[3][2])#op-(99.8, 98.7)'''

--------------------------------------------------------
8. ZIP FUNCTION
--------------------------------------------------------

zip() combines multiple lists element-wise.


Example 1

name = ['kohli','dhoni','sachin','DK']
age = [37,42,47,39]
ipl_run = [8000,6000,3000,5000]
ipl_team = ['RCB','CSK','MI','RCB']

info = list(zip(name,age,ipl_run,ipl_team))

print(info)

Output
[
('kohli',37,8000,'RCB'),
('dhoni',42,6000,'CSK'),
('sachin',47,3000,'MI'),
('DK',39,5000,'RCB')
]


--------------------------------------------------------
9. ZIP EXAMPLE 2
--------------------------------------------------------

state = ['karnataka','Tamilnadu','Telangana','Andrapradesh']
state_code = ['KA','TN','TS','AP']
capital = ['Blor','chennai','Hydrabad']

info = list(zip(state,state_code,capital))

print(info)

Output

[
('karnataka','KA','Blor'),
('Tamilnadu','TN','chennai'),
('Telangana','TS','Hydrabad'),
('Andrapradesh','AP')
]


--------------------------------------------------------
10. ZIP_LONGEST FUNCTION
--------------------------------------------------------

zip() stops at shortest list.

zip_longest() fills missing values.


from itertools import zip_longest

state = ['karnataka','Tamilnadu','Telangana','Andrapradesh']
state_code = ['KA','TN','TS','AP']
capital = ['Blor','chennai','Hydrabad']

info = list(zip_longest(state,state_code,capital,fillvalue='#'))

print(info)


Output

[
('karnataka','KA','Blor'),
('Tamilnadu','TN','chennai'),
('Telangana','TS','Hydrabad'),
('Andrapradesh','AP','#')
]

"""