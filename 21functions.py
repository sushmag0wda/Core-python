'''
🟢 9️⃣ Types of Functions
#types of function
1)no parameters no return value
2)parameters no return value
3)no parametrs return value
4)parametrs and return value

Example:
'''
def fun1():               # No param, no return
    print(10 + 20)

def fun2():               # No param, return
    return 10 + 20

def fun3(a, b):           # Param, no return
    print(a + b)

def fun4(a, b):           # Param, return
    return a + b

fun1()
res=fun2()
print(res)
fun3(10, 20)
res2=fun4(10, 20)
print(res2)
'''

🟢 1️⃣ Invoking a Function Through Variable Assignment
✅ Concept:

In Python, functions are first-class objects.
That means:

You can store a function inside a variable

You can pass a function as argument

You can return a function from another function

✅ Example: Normal Function Call vs Variable Call
# -----------------------------------
# INVOKING FUNCTION THROUGH VARIABLE
# -----------------------------------

'''
def fun1():
    print("Inside fun1")

def fun2(x, y):
    z = x + y
    print("The sum is", z)

# Normal function call
fun1()

a = 10
b = 20
fun2(a, b)

# Assigning function to variable
ptr1 = fun1     # ptr1 stores reference (address) of fun1
ptr2 = fun2     # ptr2 stores reference (address) of fun2

# Calling function using variable
ptr1()
ptr2(40, 50)
'''
🔎 What is Happening?

When you write:

ptr1 = fun1

You are NOT copying the function.

You are storing the reference (address) of the function.

So:

fun1  ───► function memory
ptr1  ───► same function memory

✔ Both point to the same function object.

🟢 2️⃣ Passing Function as Argument
✅ First-Class Functions

A function is called a First-Class Function if:

It can be assigned to a variable

It can be passed as argument

It can be returned from another function

In Python → All functions are first-class functions.

✅ Higher Order Function

A function that:

Accepts another function as argument
OR

Returns a function

is called a Higher Order Function.

✅ Example: Passing Function as Argument
# -----------------------------------
# PASSING FUNCTION AS ARGUMENT
# -----------------------------------
'''
def fun1():                 # First-class function
    print("Inside fun1")

def fun2(x, y):             # First-class function
    z = x + y
    print("The sum is", z)

def display(ptr1, ptr2):    # Higher-order function
    ptr1()                  # Calling first function
    x = 10
    y = 20
    ptr2(x, y)              # Calling second function

# Normal calls
fun1()
fun2(15, 20)

# Storing function references
ptr3 = fun1
ptr4 = fun2

# Calling using variables
ptr3()
ptr4(100, 300)

# Passing functions as arguments
display(ptr3, ptr4)
'''
🧠 Memory Understanding

When you pass:

display(ptr3, ptr4)

Actually you are passing:

display(fun1, fun2)

The function names behave like variables.

🟢 Real-Time Understanding Example

Think like this:

Calculator → does calculation
Printer → prints result
Manager → decides which function to call

The manager (higher-order function) can accept any function and execute it.

🔥 Interview Definition
✔ First-Class Function

A function that can be treated like a variable.

✔ Higher Order Function

A function that accepts another function as argument or returns a function.'''