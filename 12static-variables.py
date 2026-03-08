'''
Static Variables (Class Variables)

Static variables are shared by all objects.

Only one copy exists.

✅ Declaration

Declared inside class but outside methods.
'''
class Demo:
    x = 100   # Static variable
'''
✅ Accessing Static Variables
'''
#🔹 Inside Class
class Demo:
    x = 100

    def display(self):
        print(Demo.x)   # Using class name
        print(self.x)   # Using self


d1 = Demo()
d1.display()
#🔹 Outside Class
print(Demo.x)   # Preferred way
'''

✅ Example – Real World Application

Interest rate shared across all farmer accounts.

# -----------------------------------
# STATIC VARIABLE
# -----------------------------------
'''
class Farmer:
    r = 2.5   # Static variable (shared by all objects)

    def __init__(self, p, t):
        self.p = p
        self.t = t

    def display(self):
        SI = (self.p * self.t * Farmer.r) / 100
        print("Simple Interest:", SI)

f1 = Farmer(100000, 2)
f2 = Farmer(500000, 3)

f1.display()
f2.display()
'''
✔ Both objects use same interest rate
✔ Only one copy of interest_rate exists
'''