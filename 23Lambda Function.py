# Lambda Function
# 🔹 Definition

# A lambda function is an anonymous (nameless) function used when a function is required only once.

# 🔹 Syntax
# lambda arguments : expression

# ✔ Can have multiple arguments
# ✔ Only one expression
# ✔ Automatically returns the result

# 🔹 Example 1: Square of a Number
# Normal Function
def square(num):
    return num * num

print(square(5))

#Lambda Function
s = lambda num: num * num
print(s(5))

# 🔹 Example 2: Sum of Two Numbers
# Normal Function
def add(x, y):
    return x + y

print(add(2, 5))

#Lambda Function
m = lambda x, y: x + y
print(m(2, 5))