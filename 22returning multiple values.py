'''
🟢 Methods Returning Multiple Values

Let’s understand it clearly with structured notes.

✅ Example 1: Single Return Per Method
🔹 Concept

Each method performs one operation and returns one value.

✅ Code
'''# -----------------------------------
# SINGLE RETURN PER METHOD
# -----------------------------------

class Demo:
    def add(self, x, y):
        return x + y
        
    def sub(self, x, y):
        return x - y

    def mul(self, x, y):
        return x * y


d = Demo()

a = 10
b = 20

r1 = d.add(a, b)
r2 = d.sub(a, b)
r3 = d.mul(a, b)

print(r1)   # 30
print(r2)   # -10
print(r3)   # 200
'''
🧠 How It Works

Each function call:

d.add(a, b)

Executes one operation

Returns one value

Stored in one variable

✔ Clear
✔ Easy to read
❌ Requires multiple method calls

✅ Example 2: Method Returning Multiple Values
🔹 Concept

One method performs multiple operations
Returns multiple values at once.

✅ Code
'''# -----------------------------------
# MULTIPLE VALUES RETURN
# -----------------------------------

class Demo:
    def arith_op(self, x, y):
        res1 = x + y
        res2 = x - y
        res3 = x * y
        res4 = x / y
        return res1, res2, res3, res4


d = Demo()

a = 10
b = 20

r1, r2, r3, r4 = d.arith_op(a, b)

print(r1)   # 30
print(r2)   # -10
print(r3)   # 200
print(r4)   # 0.5
'''
🟢 What Is Actually Happening?

When you write:

return res1, res2, res3, res4

Python automatically creates a tuple.

Internally it becomes:

return (res1, res2, res3, res4)

So this:

r1, r2, r3, r4 = d.arith_op(a, b)

Is called:

🔹 Tuple Unpacking

Equivalent to:

'''
result = d.arith_op(a, b)

print(result)      # (30, -10, 200, 0.5)

r1 = result[0]
r2 = result[1]
r3 = result[2]
r4 = result[3]
'''
🟢 Visual Memory Representation
arith_op(10, 20)
        ↓
(30, -10, 200, 0.5)   ← tuple created
        ↓
r1=30, r2=-10, r3=200, r4=0.5

🔥 Why Is This More Efficient?
Example 1:
3 method calls

Example 2:
1 method call

✔ Faster
✔ Cleaner
✔ Less repetition

🟢 Important Interview Points

✔ Python does NOT truly return multiple values
✔ It returns one object (tuple)
✔ Comma creates tuple, not parentheses

Example:

a = 10, 20
print(type(a))   # <class 'tuple'>

🟢 Advanced Example (Best Practice Version)

Instead of many variables:
'''
results = d.arith_op(a, b)

print("Addition:", results[0])
print("Subtraction:", results[1])
print("Multiplication:", results[2])
print("Division:", results[3])
'''
OR better:

add, sub, mul, div = d.arith_op(a, b)
🟢 When Should You Use Multiple Return?

✔ When values are logically related
✔ When operations are done together
✔ When performance matters
✔ When designing utility/helper functions

🔥 Final Comparison
| Feature      | Example 1    | Example 2 |
| ------------ | ------------ | --------- |
| Method calls | Multiple     | Single    |
| Return type  | Single value | Tuple     |
| Efficiency   | Lower        | Higher    |
| Code length  | More         | Less      |

🧠 One-Line Exam Answer

In Python, multiple values are returned as a tuple and can be unpacked 
into multiple variables.
'''
#practice

def aop(a,b):
    res1=a+b
    res2=a-b
    res3=a*b
    res4=a/b
    return res1,res2,res3,res4

r1=aop(10,5)
print(r1) #op-(15, 5, 50, 2.0)
print(type(r1)) #op-<class 'tuple'>
print(r1[0]) #op-15
print(r1[1]) #op-5 
print(r1[2]) #op-50
print(r1[3]) #op-2.0

def aop(a,b):
    res1=a+b
    res2=a-b
    res3=a*b
    res4=a/b
    return res1,res2,res3,res4
r1,r2,r3,r4=aop(10,5)
print(r1) #op-15
print(r2) #op-5
print(r3) #op-50
print(r4) #op-2.0

