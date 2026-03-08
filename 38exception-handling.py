#Exception handling
#error occured during the runtime is called exception
#without harming the os the program should terminate this mechanism is called exception handling
'''
try:
    code which may raise exception
except:
    code to handle the exception
else:
    code to execute if no exception occured
finally:
    code to execute always
raise:
    to raise an exception explicitly
'''

##without using exception
print("enter the value for a")
a=int(input()) #3
print("enter the value for b")
b=int(input()) #0
res=a/b  #ZeroDivisionError: division by zero
print("the result is",res)
print("program executed")

'''
#this program will throw a ZeroDivisionError and the program will terminate without executing the last print statement

execution:
enter the value for a
3
enter the value for b
0
Error  res=a/b  #ZeroDivisionError: division by zero
'''


#using exception
print("enter the value for a")
a=int(input())   #3
print("enter the value for b")
b=int(input())   #0
try:
    res=a/b
    print("the result is",res)

except Exception as e:
    print("error in program")
else:
    print("No error occured")
print("program executed")
'''
#this program will not throw an error because error is handled and the last print statement will be executed

execution:
enter the value for a
3
enter the value for b
0
error in program
program executed'''

#1️⃣ Basic Exception Propagation

def fun1():
    print("Entering fun1")
    try:
        fun2()
    except Exception as e:
        print("error in fun1")
    print("leaving fun1")

def fun2():
    print("Entering fun2")
    res = 10/0
    print(res)
    print("leaving fun2")

print("pgm started")
fun1()
print("pgm end")
'''
Program: Basic Exception Propagation

Execution Flow:

1. Program starts → prints "pgm started".
2. fun1() is called.

Inside fun1():
3. Prints "Entering fun1".
4. try block calls fun2().

Inside fun2():
5. Prints "Entering fun2".
6. res = 10/0 → causes ZeroDivisionError.
7. Since fun2() has no try-except block, the exception is propagated to the caller (fun1).

Back to fun1():
8. The exception is caught in the except block.
9. Prints "error in fun1".
10. Execution continues after try-except.
11. Prints "leaving fun1".

12. Program continues in main and prints "pgm end".

Key Concept:
Exception raised in a function will propagate to the caller if it is not handled there.
'''


#2️⃣ Nested Try-Except Handling
def fun1():
    print("Entering fun1")
    try:
        fun2()
    except Exception as e:
        print("error in fun1")
    print("leaving fun1")

def fun2():
    print("Entering fun2")
    try:
        res = 10/0
        print(res)
    except Exception as e:
        print("error in fun2")
    print("leaving fun2")

print("Pgm started")
fun1()
print("Pgm end")
'''
Program: Nested Try-Except Handling

Execution Flow:

1. Program starts → prints "Pgm started".
2. fun1() is called.

Inside fun1():
3. Prints "Entering fun1".
4. try block calls fun2().

Inside fun2():
5. Prints "Entering fun2".
6. try block executes res = 10/0 → causes ZeroDivisionError.
7. The exception is caught inside fun2() itself.
8. Prints "error in fun2".
9. Execution continues normally.
10. Prints "leaving fun2".

Back to fun1():
11. Since the exception was already handled in fun2(), fun1()'s except block will NOT execute.
12. Prints "leaving fun1".

13. Program prints "Pgm end".

Key Concept:
If an exception is handled inside a function, it will not propagate to the caller.
'''


# 3️⃣ Rethrowing Exception (raise)
def fun1():
    print("Entering fun1")
    try:
        fun2()
    except Exception as e:
        print("error in fun1")
    print("leaving fun1")

def fun2():
    print("Entering fun2")
    try:
        res = 10/0
    except Exception as e:
        print("error in fun2")
        raise e
    print("leaving fun2")

print("pgm started")
fun1()
print("pgm end")
'''
Program: Rethrowing the Exception using raise

Execution Flow:

1. Program starts → prints "pgm started".
2. fun1() is called.

Inside fun1():
3. Prints "Entering fun1".
4. try block calls fun2().

Inside fun2():
5. Prints "Entering fun2".
6. try block executes res = 10/0 → ZeroDivisionError occurs.
7. except block catches the exception.
8. Prints "error in fun2".
9. raise e → rethrows the same exception to the caller.

Back to fun1():
10. fun1() catches the exception.
11. Prints "error in fun1".
12. Prints "leaving fun1".

13. Program prints "pgm end".

Key Concept:
raise keyword is used to rethrow an exception to the caller function.
'''


#4️⃣ Handling Specific Exceptions

a = int(input("Enter a value 1: "))
b = int(input("Enter a value 2: "))

try:
    c = a/b
    print(c)

except ValueError as e:
    print("It is a value Error")

except ZeroDivisionError as e:
    print("It is a ZDE")

except Exception as e:
    print("it is a error")
'''
Program: Handling Specific Exceptions

Execution Flow:

1. User enters two values.
2. Program tries to divide a by b.

Possible cases:

Case 1:
User enters text instead of number.
Example: a = 10, b = "five"
int() conversion fails → ValueError occurs.
Program prints "It is a value Error".

Case 2:
User enters b = 0.
Division by zero occurs → ZeroDivisionError.
Program prints "It is a ZDE".

Case 3:
User enters valid numbers.
Example: a = 10, b = 5
Division happens successfully.
Output = 2.0

Key Concept:
Python allows catching different exceptions using multiple except blocks.
'''


#5️⃣ Finally Block

def fun1():
    print("Entering fun1")
    try:
        fun2()
    except Exception as e:
        print("Error in fun1")
        raise e
    finally:
        print("leaving fun1")

def fun2():
    print("Entering fun2")
    try:
        c = 10/0
        print(c)
    except Exception as e:
        print("Error in fun2")
        raise e
    finally:
        print("leaving fun2")

print("pgm started")

try:
    fun1()

except Exception as e:
    print("Error in main")

print("Pgm end")
'''
Program: Finally Block

Concept:
The finally block will ALWAYS execute whether an exception occurs or not.

Execution Flow:

1. Program starts → prints "pgm started".
2. main try block calls fun1().

Inside fun1():
3. Prints "Entering fun1".
4. try block calls fun2().

Inside fun2():
5. Prints "Entering fun2".
6. try block executes 10/0 → ZeroDivisionError.
7. except block catches the error.
8. Prints "Error in fun2".
9. raise e → exception sent back to fun1.

10. finally block executes.
11. Prints "leaving fun2".

Back to fun1():
12. except block catches the exception.
13. Prints "Error in fun1".
14. raise e → exception sent to main.

15. finally block executes.
16. Prints "leaving fun1".

Back to main():
17. except block catches exception.
18. Prints "Error in main".

19. Program prints "Pgm end".

Key Concept:
finally block executes no matter what happens in try or except.
'''

