# -------------------------------
# BITWISE OPERATORS
# -------------------------------

a = 5   # Binary: 0101
b = 4   # Binary: 0100

print(a | b)  
# OR (|) → Result is 1 if at least one bit is 1
# 0101
# 0100
# ----
# 0101  → 5

print(a & b)  
# AND (&) → Result is 1 only if both bits are 1
# 0101
# 0100
# ----
# 0100  → 4

print(a ^ b)  
# XOR (^) → Result is 1 if bits are different
# 0101
# 0100
# ----
# 0001  → 1

print(a << 1)  
# Left Shift (<<) → Shifts bits left (multiply by 2)
# 0101 → 1010  → 10

print(a >> 1)  
# Right Shift (>>) → Shifts bits right (divide by 2)
# 0101 → 0010  → 2


# -------------------------------
# ARITHMETIC OPERATORS
# -------------------------------

print(5 + 2)  
# + Addition → 7

print(5 - 2)  
# - Subtraction → 3

print(5 * 2)  
# * Multiplication → 10

print(5 / 2)  
# / Division → 2.5

print(5 % 2)  
# % Modulus → Remainder → 1

print(2 ** 3)  
# ** Exponent (Power) → 2^3 → 8

print(5 // 2)  
# // Floor Division → Removes decimal → 2


# -------------------------------
# RELATIONAL OPERATORS
# -------------------------------

print(5 > 3)    
# > Greater than → True

print(5 < 10)   
# < Less than → True

print(5 >= 5)   
# >= Greater than or equal → True

print(5 <= 4)   
# <= Less than or equal → False

print(5 == 5)   
# == Equal to → True

print(5 != 3)   
# != Not equal to → True
'''
📌 Final Summary

✔ Python treats everything as an object
✔ Dynamic typing and dynamic memory sizing
✔ Variables store references
✔ Must follow naming rules
✔ Bitwise operators work on binary values
✔ Arithmetic and relational operators are commonly used
'''