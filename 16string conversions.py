'''5️⃣ ASCII & Character Conversion

Computers store characters as numbers using ASCII (American Standard Code for Information Interchange).

🔹 ord() Function

Returns ASCII value.
'''
print(ord('A'))   # 65
print(ord('a'))   # 97
# 🔹 chr() Function

# Returns character from ASCII value.

print(chr(65))   # A
print(chr(97))   # a
# 🔹 Case Conversion Logic (Using ASCII)

# ✔ Difference between uppercase and lowercase = 32

# Uppercase → Lowercase

# Add 32

ch = 'A'
print(chr(ord(ch) + 32))   # a

str=input("Enter a string: ")
newstr=""
ascii=0
for i in str:
    data=str[i]
    ascii=ord(data)
    if ascii>=65 and ascii<=90:
        newstr+=chr(ascii+32)
    else:
        newstr+=data

#Lowercase → Uppercase

# Subtract 32

ch = 'a'
print(chr(ord(ch) - 32))   # A

str=input("Enter a string: ")
newstr=""
ascii=0
for i in str:
    data=str[i]
    ascii=ord(data)
    if ascii>=97 and ascii<=122:
        newstr+=chr(ascii-32)
    else:
        newstr+=data

#swapcase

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

#✔ Easier than manual ASCII conversion

# STRING COMPARISON
# -----------------------------------

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

if str1 > str2:
    print(str1, "is greater")

elif str2 > str1:
    print(str2, "is greater")

else:
    print("Both are equal")

#👉 Comparison is based on ASCII values.