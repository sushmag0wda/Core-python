# Closure in Python

# A closure is when a function inside another function remembers the variables of the outer function,
# even after the outer function finishes execution.

def outer_function(x):
    def inner_function(y):
        return x + y  # 'x' is remembered from outer_function
    return inner_function  # Returns inner function address(closure)

closure = outer_function(10)

# Call the closure with different values of 'y'
print(closure(5))  # Output: 15 (10 from outer + 5 from inner)
print(closure(20)) # Output: 30 (10 from outer + 20 from inner)
'''
Flow of Control

Start
  │
  ▼
closure = outer_function(10) ─────────────► Function call to outer_function(10)
                                            │
                                            ▼
                                      x = 10 stored
                                            │
                                            ▼
                                return inner_function (addr 2000)
                                            │
                                            ▼
                                      closure = 2000
                                            │
                                            ▼
closure(5) ───────────────────────────────► Function call to inner_function(5)
                                            │
                                            ▼
                                      return 10 + 5 = 15
                                            │
                                            ▼
                                         15
                                            │
                                            ▼
closure(20) ──────────────────────────────► Function call to inner_function(20)
                                            │
                                            ▼
                                      return 10 + 20 = 30
                                            │
                                            ▼
                                         30
                                            │
                                            ▼
                                           End
🔹 Step-by-Step Execution
Step 1

closure = outer_function(10)

When outer_function(10) is called:

x = 10
inner_function(y) is defined
It does NOT execute
Returns the inner function

So:

closure → inner_function (with x = 10 stored)

Memory idea:

outer_function → 1000
inner_function → 2000
closure = 2000
Step 2

closure(5)

Calls inner_function(5)
It remembers x = 10
10 + 5 = 15

Output:

15
Step 3

closure(20)

Calls inner_function(20)
Still remembers x = 10
10 + 20 = 30

Output:

30
🔹 Final Output
15
30

Closure vs Decorator
| Feature        | Closure                  | Decorator                       |
| -------------- | ------------------------ | ------------------------------- |
| Purpose        | Remember outer variables | Modify function behaviour       |
| Outer function | May take variables       | Takes a function                |
| Return         | Inner function           | Inner function                  |
| Use case       | Data hiding              | Logging, authentication, timing |

'''