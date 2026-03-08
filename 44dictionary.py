"""
-------------------------------------------------
1. DICTIONARY BASICS & SYNTAX
-------------------------------------------------

Features
--------
• Mutable → Values can be changed
• No Duplicate Keys → If duplicate key is given, last value overwrites
• Dynamic Nature → Size changes when items are added or removed

Syntax
------
variable_name = { key1:value1 , key2:value2 , key3:value3 }

Example
------

d = {"name":"Rama","age":24,"height":5.6,"place":"B'lore"}

MEMORY MAP

d
 |
1000
 |
 |---- "name"  ----> "Rama"
 |---- "age"   ----> 24
 |---- "height"----> 5.6
 |---- "place" ----> "B'lore"

Adding new element

d["phno"] = 998866

d
 |
1000
 |
 |---- "name"  ----> "Rama"
 |---- "age"   ----> 24
 |---- "height"----> 5.6
 |---- "place" ----> "B'lore"
 |---- "phno"  ----> 998866



-------------------------------------------------
2. TRAVERSING A DICTIONARY
-------------------------------------------------

student_info = {
"name":"Rama",
"age":22,
"mob":998866,
"addr":"B'lore"
}

MEMORY STRUCTURE

student_info
 |
1000
 |
 |---- "name" ----> "Rama"
 |---- "age"  ----> 22
 |---- "mob"  ----> 998866
 |---- "addr" ----> "B'lore"


1) Fetch only KEYS

for i in student_info:
    print(i)

Output
name
age
mob
addr


2) Fetch only VALUES

for i in student_info:
    print(student_info[i])

Output
Rama
22
998866
B'lore


3) Fetch BOTH

for i in student_info:
    print(i , student_info[i])

Output
name Rama
age 22
mob 998866
addr B'lore


INBUILT FUNCTIONS

student_info.keys()   → returns all keys
student_info.values() → returns all values
student_info.items()  → returns key,value pairs



-------------------------------------------------
3. NESTED DICTIONARY
-------------------------------------------------

Emp = {
"name":"Dinga",
"age":24,
"add":{"Per":"Mysore","Curr":"B'lore"},
"height":5.4,
"mob":{"mob1":9988,"mob2":6677}
}

MEMORY MAP

Emp
 |
1000
 |
 |---- "name" ----> "Dinga"
 |---- "age"  ----> 24
 |---- "add"  ----> 2000
 |---- "height" ---> 5.4
 |---- "mob"  ----> 3000


2000 (Nested address for add)

 |---- "Per"  ----> "Mysore"
 |---- "Curr" ----> "B'lore"


3000 (Nested address for mob)

 |---- "mob1" ----> 9988
 |---- "mob2" ----> 6677


Accessing Values

Emp["add"]["Curr"]  → B'lore
Emp["mob"]["mob1"]  → 9988



-------------------------------------------------
4. SHALLOW COPY vs DEEP COPY
-------------------------------------------------

Original Dictionary

Emp
 |
1000
 |
 |---- name ----> "Dinga"
 |---- age  ----> 24
 |---- add  ----> 2000


2000
 |
 |---- "Per"  ----> "Mys"
 |---- "Curr" ----> "B'lore"



A) DIRECT ASSIGNMENT (Shallow Reference)

E1 = Emp

E1
 |
1000   (Same Address)

Both point to SAME memory.

If Emp["age"] changes → E1 also changes



B) copy()

E1 = Emp.copy()

Outer dictionary copied
Nested objects still shared

Emp["add"] and E1["add"] point to SAME address



C) DEEP COPY

import copy
E2 = copy.deepcopy(Emp)

Emp
 |
1000

E2
 |
4000

Nested structures also copied separately

Changing Emp will NOT affect E2.



-------------------------------------------------
5. ZIP FUNCTION
-------------------------------------------------

zip() combines multiple lists into tuples


Example 1

id   = [101,102,103,104]
name = ["Rama","Sita","Hari","Krishna"]

info = dict(zip(id,name))

Result

info
 |
1000
 |
 |---- 101 ----> "Rama"
 |---- 102 ----> "Sita"
 |---- 103 ----> "Hari"
 |---- 104 ----> "Krishna"



Example 2 (Complex Zip)

Emp_id   = [1,2,3,4]
Emp_name = ["Dinga","Dingi","Sundra","Sundri"]
sal      = [2000,5000,1000,500]

Step 1

zip(Emp_name , sal)

[
('Dinga',2000)
('Dingi',5000)
('Sundra',1000)
('Sundri',500)
]


Step 2

final = dict(zip(Emp_id , info))


final
 |
1000
 |
 |---- 1 ----> ('Dinga',2000)
 |---- 2 ----> ('Dingi',5000)
 |---- 3 ----> ('Sundra',1000)
 |---- 4 ----> ('Sundri',500)

-------------------------------------------------
"""