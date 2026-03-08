# Closure in Python

# A closure is when a function inside another function remembers the variables of the outer function, even after the outer function finishes execution.

def outer():
    print("Inside outer")
    
    def inner():
        print("Inside inner")
        
    return inner

ref = outer()  
print(ref)     
ref()
'''
Flow of Control

Start
  │
  ▼
ref = outer()  ────────────────► Function call to outer()
                                 │
                                 ▼
                           Entering outer()
                                 │
                                 ▼
                       print("Inside outer")
                                 │
                                 ▼
                       return inner (addr 2000)
                                 │
                                 ▼
                        ref = 2000
                                 │
                                 ▼
                        print(ref)
                                 │
                                 ▼
                   <function inner at 2000>
                                 │
                                 ▼
ref()  ───────────────────────► Function call to inner()
                                 │
                                 ▼
                           Entering inner()
                                 │
                                 ▼
                       print("Inside inner")
                                 │
                                 ▼
                                End
🔹 Step-by-Step Execution
Step 1
ref = outer()

When outer() is called:

"Inside outer" is printed.

The function does not call inner()

Instead, it returns the inner function object

So ref now stores the address of inner function.

Example (memory idea):

outer -> 1000
inner -> 2000
ref = 2000
Step 2
print(ref)

This prints something like:

<function outer.<locals>.inner at 0x00000123456>

It shows the memory address of the inner function.

Step 3
ref()

Now the inner function executes.

Output:

Inside inner


Final Output
Inside outer
<function outer.<locals>.inner at 0x...>
Inside inner'''

'''
Closure vs Decorator
| Feature        | Closure                  | Decorator                       |
| -------------- | ------------------------ | ------------------------------- |
| Purpose        | Remember outer variables | Modify function behaviour       |
| Outer function | May take variables       | Takes a function                |
| Return         | Inner function           | Inner function                  |
| Use case       | Data hiding              | Logging, authentication, timing |

'''