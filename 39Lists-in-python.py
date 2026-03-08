'''
====================================================
1. INTRODUCTION TO DATA STRUCTURES
====================================================

Memory usage comparison:

Microprocessor (MP):
---------------------
Microprocessors use registers such as:
AX, BX, CX, DX

These registers act as general purpose memory.

Example:
AX = 10
BX = 20
CX = 30

But registers can store only a limited number of values.

----------------------------------------------------

RAM Drawbacks (Without Data Structures):

If we store values using variables:

1 value  -> 1 variable
10 values -> 10 variables
100 values -> 100 variables

Example:
a = 10
b = 20
c = 30
d = 40

Problems:
1. Too many variables needed
2. Searching is difficult
3. Sorting is difficult
4. Program becomes complex

To solve this problem we use DATA STRUCTURES.

====================================================
2. ARRAY
====================================================

Array Structure Example:

[10 | 20 | 30 | 40 | 50]

Memory is stored in contiguous locations.

Advantages:
-------------
1. Fast access using index
2. Efficient searching
3. Efficient sorting

Disadvantages:
---------------
1. Homogeneous
   Only same type of data allowed.

Example:
[10,20,30] ✔
[10,"Rama",20.5] ✘

2. Static size
   Size cannot be changed dynamically.

3. Memory waste can occur.

====================================================
3. LINKED LIST
====================================================

Linked List Features:

1. Heterogeneous
   Can store different data types.

Example:
[10, 20.5, "Rama", True]

2. Dynamic in nature
   Memory can grow or shrink.

3. Maintains insertion order

Example:
[10,20,30] -> order preserved

4. Duplicates allowed

Example:
[10,20,10,30]

5. Mutable
   Elements can be modified.

====================================================
4. PYTHON LIST
====================================================

Syntax:
--------

list_name = [value1, value2, value3, ... ]

Example:
L1 = [10, 20.5, True, "Python"]

Supported Data Types:
----------------------

int
float
complex
string
boolean

Example:
L1 = [10, 20.5, 2+3j, "Python", True]

Core Features of Python Lists:
--------------------------------

1. Heterogeneous
   Different types allowed.

2. Dynamic
   Size can change anytime.

3. Maintains insertion order

4. Duplicates allowed

5. Mutable
   Elements can be modified.

====================================================
5. INDEXING
====================================================

Example List:

a = [10,20,30,40,50,60,70,80,90]

Positive Indexing (Left → Right)

Index:   0  1  2  3  4  5  6  7  8
Value:  10 20 30 40 50 60 70 80 90

Example:
a[1] -> 20
a[4] -> 50

Negative Indexing (Right → Left)

Index:  -9 -8 -7 -6 -5 -4 -3 -2 -1
Value:  10 20 30 40 50 60 70 80 90

Example:
a[-1] -> 90
a[-3] -> 70

Length of list:

len(a)

Output:
9

====================================================
6. SLICING
====================================================

Syntax:

list[start : end : step]

Example List:

a = [10,20,30,40,50,60,70,80,90]

Examples:

a[0:3]
Output:
[10,20,30]

a[5:8:2]
Output:
[60,80]

a[7:3:-1]
Output:
[80,70,60,50]

Reverse the list:

a[::-1]

Output:
[90,80,70,60,50,40,30,20,10]



====================================================
8. SHALLOW COPY
====================================================

Example:

a = [10,20,30]
a1 = a

Both variables point to the SAME memory location.

Memory:
1000 -> [10,20,30]

a -> 1000
a1 -> 1000

If we modify 'a':

a.remove(30)

Then a1 also changes.

====================================================
9. DEEP COPY
====================================================

Example:

a = [10,20,30]
b = a.copy()

Memory:
1000 -> [10,20,30]
2000 -> [10,20,30]

a -> 1000
b -> 2000

If we modify 'a', 'b' will NOT change.

====================================================
10. LIST OPERATIONS
====================================================

Concatenation (+)

[1,2] + [3,4]

Output:
[1,2,3,4]

--------------------------------

Repetition (*)

[1,2] * 2

Output:
[1,2,1,2]

--------------------------------

Membership Operators

in
not in

Example:

3 in [1,2,3,4]
Output:
True

--------------------------------

Unsupported Operations

Lists do NOT support:

-
/

Example:
[1,2,3] - [2]

Invalid operation

====================================================
11. BUILT-IN FUNCTIONS
====================================================

max()

Example:
max([10,20,30])

Output:
30

--------------------------------

min()

Example:
min([10,20,30])

Output:
10

--------------------------------

all()

Returns True if all values are True / non-zero.

Example:
all([1,2,3])

Output:
True

--------------------------------

any()

Returns True if at least one value is True.

Example:
any([0,0,5])

Output:
True

--------------------------------

sorted()

Example:
sorted([30,10,20])

Output:
[10,20,30]

--------------------------------

Descending order:

sorted(a, reverse=True)

Example:
sorted([10,20,30], reverse=True)

Output:
[30,20,10]

====================================================
END OF LIST NOTES
====================================================
'''