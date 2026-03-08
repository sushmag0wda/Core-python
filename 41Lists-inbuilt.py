"""
========================================================
PYTHON LISTS – COMPLETE NOTES
========================================================

--------------------------------------------------------
1. INBUILT METHODS IN LIST (PART 1)
--------------------------------------------------------

a = [10, 20, 30, 40, 50, 60]

print(a)
Output → [10, 20, 30, 40, 50, 60]


INSERT METHOD
--------------
Syntax: list.insert(index, value)

Example:
a.insert(2, 25)

Explanation:
Index = 2
Value = 25

print(a)
Output → [10, 20, 25, 30, 40, 50, 60]


APPEND METHOD
--------------
append() adds element at the END of the list.

a.append(70)
print(a)
Output → [10,20,25,30,40,50,60,70]

a.append(80)
print(a)
Output → [10,20,25,30,40,50,60,70,80]

a.append(90)
print(a)
Output → [10,20,25,30,40,50,60,70,80,90]

Note:
append() accepts ONLY ONE value.

Example:
a.append(100,110,120)  ❌ ERROR


EXTEND METHOD
--------------
extend() adds multiple elements from another list.

b = [100,110,120]

a.extend(b)

print(a)
Output →
[10,20,25,30,40,50,60,70,80,90,100,110,120]


Another Example:

a.extend([130,140,150])

print(a)
Output →
[10,20,25,30,40,50,60,70,80,90,
100,110,120,130,140,150]


--------------------------------------------------------
2. MEMORY VISUALIZATION
--------------------------------------------------------

Example List

a = [10,20,30,40,50,60]

Memory Map

a
 |
1000 → [10 | 20 | 30 | 40 | 50 | 60]
         0    1    2    3    4    5


--------------------------------------------------------
3. REMOVAL METHODS
--------------------------------------------------------

a = [10,20,30,40,50,60,70]

REMOVE METHOD
--------------
Removes specific value

a.remove(30)

print(a)
Output → [10,20,40,50,60,70]


POP METHOD
-----------
Removes LAST element by default.

a.pop()

print(a)
Output → [10,20,40,50,60]

a.pop()

print(a)
Output → [10,20,40,50]


CLEAR METHOD
-------------
Removes all elements.

a.clear()

print(a)
Output → []


DEL KEYWORD
-------------
Deletes the entire variable.

del a

print(a)
Output → ERROR (a is not defined)


COUNT METHOD
-------------
Counts occurrences of element.

a = [10,20,10,30,10]

print(a.count(10))

Output → 3


--------------------------------------------------------
4. TRAVERSING A LIST
--------------------------------------------------------

a = [10,20,30,40,50]

for data in a:
    print(data)

Output (vertical)

10
20
30
40
50


INDEX + VALUE USING ENUMERATE

for index, data in enumerate(a):
    print(index," ",data)

Output

0 10
1 20
2 30
3 40
4 50


--------------------------------------------------------
5. LIST FUNCTION
--------------------------------------------------------
list() is a built-in function to create list from other iterables.
a = list(range(5))
Output → [0,1,2,3,4]

b = list(range(5,15))
Output → [5,6,7,8,9,10,11,12,13,14]

c = list(range(2,12,3))
Output → [2,5,8,11]


--------------------------------------------------------
6. LIST COMPREHENSION LOGIC
--------------------------------------------------------
list comprehension is a concise way to create lists.

Example 1

a = [10,20,30,40,50]
b = []

for data in a:
    newdata = data + 1
    b.append(newdata)

print(b)

Output
[11,21,31,41,51]


--------------------------------------------------------
7. LIST COMPREHENSION EXAMPLES
--------------------------------------------------------

Example 2 – Square numbers

a = [1,2,3,4,5]

Result
[1,4,9,16,25]


Example 3 – Convert to uppercase

a = ["rama","sita","ravana"]

for data in a:
    newdata = data.upper()
    b.append(newdata)

print(b)

Output
["RAMA","SITA","RAVANA"]


--------------------------------------------------------
8. INTERVIEW QUESTION – MATRIX DIAGONAL
--------------------------------------------------------

Matrix

A = [
     [1,2,3],
     [4,5,6],
     [7,8,9]
    ]

Formula

a[i][len(a)-1-i]

Calculation

a[0][3-1-0] = a[0][2] = 3
a[1][3-1-1] = a[1][1] = 5
a[2][3-1-2] = a[2][0] = 7


--------------------------------------------------------
9. NESTED FOR LOOPS
--------------------------------------------------------

r = [11,12,13,14,15,16,17]

A = [
     [0,10,20],
     [30,40,50],
     [60,70,80]
    ]

for row in A:
    for col in row:
        r.append(col+10)

print(r)

Output
[11,12,13,14,15,16,17,
10,20,30,40,50,60,70,80,90]

'''
tracing:
1. row = [0,10,20]
   col = 0 → r.append(0+10)
   col = 10 → r.append(10+10)
   col = 20 → r.append(20+10)
   
2. row = [30,40,50]
   col = 30 → r.append(30+10)
   col = 40 → r.append(40+10)
   col = 50 → r.append(50+10)
3. row = [60,70,80]
   col = 60 → r.append(60+10)
   col = 70 → r.append(70+10)
   col = 80 → r.append(80+10)
'''

--------------------------------------------------------
10. SHALLOW COPY vs DEEP COPY
--------------------------------------------------------

SHALLOW COPY

a = [10,20,30,[40.0]]

b = a        (Reference Copy)
or
b = a.copy()

Modify nested list

a[3][0] = 100

print(a)
[10,20,30,[100]]

print(b)
[10,20,30,[100]]

Reason:
Both a and b refer to SAME inner list memory.


Memory Diagram

a ----→ 1000
            |
            → [10,20,30,2000]
                          |   
                          |-→ [40.0]
b ----→ 1000




--------------------------------------------------------
DEEP COPY
--------------------------------------------------------

import copy

a = [10,20,30,[40.0]]

b = copy.deepcopy(a)

a[3][0] = 100

print(a)
[10,20,30,[100]]

print(b)
[10,20,30,[40.0]]

Reason:
Deep copy creates NEW memory for nested objects.


Memory Diagram

a ----→ 1000 → [10,20,30,2000]
b ----→ 3000 → [10,20,30,4000]

2000 → [100]
4000 → [40.0]

========================================================
END OF NOTES
========================================================
"""