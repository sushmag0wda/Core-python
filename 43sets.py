"""
========================================================
PYTHON SETS – COMPLETE NOTES
========================================================

--------------------------------------------------------
1. CHARACTERISTICS OF SET
--------------------------------------------------------

• Heterogeneous
  A set can store different types of data.

  Example:
  {10, 20.5, "Rama", True}

• Dynamic in Nature
  Size of the set can grow or shrink.

• Mutable
  Elements can be added or removed.

• Duplicates NOT Allowed
  If duplicate values are inserted, only one is stored.

• No Insertion Order
  Elements are stored in random order.

• No Indexing and Slicing
  Sets do NOT support indexing or slicing.


--------------------------------------------------------
2. SYNTAX
--------------------------------------------------------

variable_name = {ele1, ele2, ele3}

Example
s = {10, 20, 30}

Empty Set

s = set()


--------------------------------------------------------
3. EXAMPLE 1
--------------------------------------------------------

s1 = {10, 20, 10.0, 21.1, 'rama'}

print(s1)

Output
{10, 20, 21.1, 'rama'}

Explanation
10 and 10.0 are considered duplicates because they are equal.

print(type(s1))

Output
<class 'set'>


--------------------------------------------------------
4. EXAMPLE 2
--------------------------------------------------------

s2 = {'abcd', 1234, 123, 9.0, 7}

print(s2)

Output (order may change)
{'abcd', 123, 1234, 7, 9.0}

print(len(s2))

Output
5

print(type(s2))

Output
<class 'set'>


--------------------------------------------------------
5. INDEXING AND SLICING ERROR
--------------------------------------------------------

print(s2[2])

Error
TypeError: 'set' object is not subscriptable


print(s2[:2])

Error
TypeError: 'set' object is not subscriptable


Reason
Sets do not support indexing or slicing.


--------------------------------------------------------
6. INSERTING ELEMENTS INTO SET
--------------------------------------------------------

s1 = set()

for i in range(4):
    data = int(input("Enter a number: "))
    s1.add(data)

print(s1)

Example Output
{8, 2, 4, 6}


add()

• Used to insert one element into a set.


--------------------------------------------------------
7. DELETING ELEMENTS FROM SET
--------------------------------------------------------

s2 = {10, 12.2, "Rama", 20, 60}

print(s2)

s2.discard("rama")

print(s2)

Note
Sets are case-sensitive.
"Rama" ≠ "rama"


remove()

s2.remove(10)

print(s2)


Difference between remove() and discard()

remove()

• Removes element
• Gives ERROR if element not present

discard()

• Removes element
• Does NOTHING if element not present


--------------------------------------------------------
8. TRAVERSING SET
--------------------------------------------------------

s1 = {0.4, 7, 2, 1, 4, 5}

for i in s1:
    print(i)

Note
Order will not be maintained.


--------------------------------------------------------
9. WHILE LOOP ERROR
--------------------------------------------------------

i = 0

while(i < len(s1)):
    print(s1[i])
    i += 1

Error
TypeError: 'set' object is not subscriptable

Reason
Sets do not support indexing.


--------------------------------------------------------
10. SET MATHEMATICAL OPERATIONS
--------------------------------------------------------

s1 = {1,2,3,4}
s2 = {3,4,5,6}


Union
All elements from both sets

print(s1.union(s2))

Output
{1,2,3,4,5,6}


Intersection
Common elements

print(s1.intersection(s2))

Output
{3,4}


Difference

print(s1.difference(s2))

Output
{1,2}

print(s2.difference(s1))

Output
{5,6}


Symmetric Difference
Uncommon elements

print(s1.symmetric_difference(s2))

Output
{1,2,5,6}


--------------------------------------------------------
11. DISJOINT SETS
--------------------------------------------------------

s1 = {1,2,3,4}
s2 = {2,3,4,5}
s3 = {5,6,7,8}

print(s1.isdisjoint(s2))

Output
False
(Common elements exist)


print(s1.isdisjoint(s3))

Output
True
(No common elements)


Definition

Common element → Joint set

No common element → Disjoint set


--------------------------------------------------------
12. SUPERSET AND SUBSET
--------------------------------------------------------

s = {1,2,3,4}
s1 = {1,2}

print(s.issuperset(s1))

Output
True


print(s.issubset(s1))

Output
False


print(s1.issuperset(s))

Output
False


print(s1.issubset(s))

Output
True


--------------------------------------------------------
13. FROZENSET
--------------------------------------------------------

frozenset is an immutable version of set.


Syntax

variable_name = frozenset([elements])


Example

s = frozenset([10,20,30,40])

print(s)

Output
frozenset({10,20,30,40})


Not Allowed

s.add(100)
s.remove(20)
s.discard(30)

Reason
frozenset is immutable.


--------------------------------------------------------
14. IMPORTANT CONSTRAINTS
--------------------------------------------------------

Nested Sets

s = {10,20,{10.0,20.0},30}

Error
TypeError: unhashable type: 'set'

Reason
Sets cannot contain another set because sets are mutable.


--------------------------------------------------------
15. LIST INSIDE SET
--------------------------------------------------------

s = {"Rama","Sita",["Python","Java"]}

Error
TypeError: unhashable type: 'list'

Reason
Lists are mutable.


--------------------------------------------------------
16. TUPLE INSIDE SET
--------------------------------------------------------

s = {11.1,12.2,(1,2,3),13.3}

Output
Works correctly.


Reason
Tuples are immutable so they are allowed inside sets.


========================================================
END OF SET NOTES
========================================================
"""