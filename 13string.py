'''
 Strings in Python
✅ What is a String?

A string is a collection of characters.
Strings are immutable → Cannot be changed after creation.

name = "Rama"

If you modify it, Python creates a new object.

🔹 Indexing in Strings

Python supports positive and negative indexing.

Example:

s = "PYTHON"
Positive Indexing (Left → Right)
P	Y	T	H	O	N
0	1	2	3	4	5
print(s[0])   # P
print(s[3])   # H
Negative Indexing (Right → Left)
P	Y	T	H	O	N
-6	-5	-4	-3	-2	-1
print(s[-1])   # N
print(s[-3])   # H
🔹 String Slicing
Syntax:
string[start : stop : step]

✔ start → inclusive
✔ stop → exclusive
✔ step → skip value

Example:'''
s = "PYTHON"

print(s[0:4])    # PYTH
print(s[1:5])    # YTHO
print(s[::2])    # PTO
'''
🔁 Reversing a String
'''
print(s[::-1])   # NOHTYP

'''
🔹 Arithmetic Operations on Strings
✅ 1. Concatenation (+)

Joins two strings.
'''
a = "Rama"
b = "Sita"

print(a + b)   # RamaSita
'''
✅ 2. Multiplication (*)

Repeats a string.
'''
print("Rama" * 3)
# RamaRamaRama
'''
❌ Unsupported Operations
# "Rama" - "Sita"  ❌ Not allowed
# "Rama" / 2       ❌ Not allowed

Only + and * work with strings.
'''

#🐍 1️⃣ Indexing and Slicing
# -----------------------------------
# INDEXING AND SLICING
# -----------------------------------

s = "RajaRamMohanRoy"

print(len(s))        # 15 → Length of string
print(s)             # RajaRamMohanRoy → Full string

# Positive Indexing (Left to Right)
print(s[0])          # R → First character

# Negative Indexing (Right to Left)
print(s[-15])        # R → First character using negative index

# Slicing (start : stop)
print(s[0:4])        # Raja → index 0 to 3
print(s[4:7])        # Ram → index 4 to 6
print(s[7:12])       # Mohan → index 7 to 11
print(s[12:])        # Roy → index 12 to end

print(s[:9])         # RajaRamMo → start to index 8
print(s[:])          # RajaRamMohanRoy → full string

# Reverse string
print(s[::-1])       # yoRnahoMmaRajaR

# When start > stop (no step given) → empty
print(s[12:3])       # '' → No output

# Reverse slicing using negative step
print(s[12:3:-1])    # Reverse from index 12 to 4
print(s[-12:-5])     # Characters using negative indices
print(s[-4::-1])     # Reverse from -4 index to start
print(s[::3])        # Step 3 → Every 3rd character
print(s[10:6:-1])    # Reverse between 10 and 7
print(s[:-10:-1])    # Reverse till -10 index
print(s[-4:-9])      # '' → No output
print(s[-4:-9:-1])   # Reverse between -4 and -8
print(s[-1:-15])     # '' → No output
print(s[10:4:-1])    # Reverse between 10 and 5


#🐍 2️⃣ Removing Spaces Using While Loop
# -----------------------------------
# REMOVE SPACES FROM STRING
# -----------------------------------

s = input("Enter a string: ")
i = 0
newstr = ""
while i < len(s):
    if s[i] != " ":          # Skip spaces
        newstr += s[i]
    i += 1
print(newstr)

#🐍 3️⃣ String Searching Methods
# -----------------------------------
# STRING SEARCH METHODS
# -----------------------------------

s = "if you think you can or you cant,you are right"
print(s.count("you"))    # 4 → Total occurrences
print("you" in s)       # True → Membership operator
print(s.find("you"))    # 3 → First occurrence index
print(s.index("you"))   # 3 → Same as find (error if not found)
print(s.rfind("you"))   # 33 → Last occurrence index
print(s.rindex("you"))  # 33 → Same as rfind
print(s.find("python")) # -1 → Not found
# print(s.index("python"))  → ERROR (ValueError)

#🐍Checking String Type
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

 
# String Arithmetic Operations
# -----------------------------------
# STRING OPERATIONS
# -----------------------------------

str1 = "rama"
str2 = "sita"

str3 = str1 + str2
print(str3)        # ramasita

str6 = str1 * 3
print(str6)        # ramaramarama

# str1 - str2 → ERROR
# str1 / str2 → ERROR



#🐍 9️⃣ Format Method
name = input("Enter name: ")
age = int(input("Enter age: "))
eid = int(input("Enter eid: "))

print("name={}\nage={}\neid={}".format(name, age, eid))



#🐍 1️⃣1️⃣ Integer Interning (Memory Concept)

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

'''
🟢 Question 4: Reverse a String (Without Inbuilt Functions)
✅ Goal

Reverse string manually
❌ No [::-1]
❌ No reversed()

✅ Code
# -----------------------------------
# REVERSE STRING WITHOUT INBUILT
# -----------------------------------
'''
s = input("Enter a string: ")

new = ""

for i in s:
    new = i + new     # Prepending

print("Reversed string:", new)
'''
🧠 Why This Works

Each character is added to the front of new string.

Example: "amar"

| Step | i | new = i + new | Result |
| ---- | - | ------------- | ------ |
| 1    | a | a + ""        | a      |
| 2    | m | m + a         | ma     |
| 3    | a | a + ma        | ama    |
| 4    | r | r + ama       | rama   |

Final Output: rama

📌 Interview Tip

Time Complexity → O(n²)
(Because string concatenation creates new object each time)

Better version uses list + join (but that’s advanced).

🟢 Question 5: Remove Duplicate Characters
✅ Goal

Remove duplicate characters
❌ No set()

✅ Code
# -----------------------------------
# REMOVE DUPLICATE CHARACTERS
# -----------------------------------
'''
s = input("Enter a string: ")
new = ""
for i in s:
    if i not in new:
        new = new + i
print("After removing duplicates:", new)
'''
🧠 Example

Input:

Hello

Step-by-step:

| Character | Already in new? | new  |
| --------- | --------------- | ---- |
| H         | No              | H    |
| e         | No              | He   |
| l         | No              | Hel  |
| l         | Yes             | Hel  |
| o         | No              | Helo |

Output:

Helo
📌 Important Point

✔ Order is preserved
✔ First occurrence is kept
✔ Case-sensitive

🟢 Question 6: Remove Duplicate Words in Sentence
✅ Goal

Remove duplicate words
Using .split()

✅ Code
# -----------------------------------
# REMOVE DUPLICATE WORDS
# -----------------------------------
'''
s = input("Enter a sentence: ")

words = s.split()
new = ""

for word in words:
    if word not in new:
        new = new + word + " "

print("After removing duplicates:", new)
'''
🧠 Example

Input:

Rama is eating Rama is dancing

Split List:

['Rama', 'is', 'eating', 'Rama', 'is', 'dancing']

Process:

| Word    | In new? | new                    |
| ------- | ------- | ---------------------- |
| Rama    | No      | Rama                   |
| is      | No      | Rama is                |
| eating  | No      | Rama is eating         |
| Rama    | Yes     | skip                   |
| is      | Yes     | skip                   |
| dancing | No      | Rama is eating dancing |


Output:

Rama is eating dancing

✔ Cleaner
✔ More accurate

'''