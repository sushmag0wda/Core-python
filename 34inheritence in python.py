# Creating Object of Child Class
# Example 1
class parent:
    def __init__(self):
        self.a=10

class child(parent):
    def __init__(self):
        self.b=20

c1=child()
print(c1.b)
#print(c1.a)
'''
Explanation
Child class constructor runs.
Parent constructor is NOT automatically called.
So attribute 'a' is not created.

Error:

'child' object has no attribute 'a'''
#to avoid this error we have to call parent constructor manually.
#Example 2 (Calling Parent Constructor Manually)
class parent:
    def __init__(self):
        self.a=10

class child(parent):
    def __init__(self):
        parent.__init__(self)
        self.b=20

c1=child()
print(c1.b)
print(c1.a)

'''Explanation

Here we manually call the parent constructor.

parent.__init__(self)

Now both variables exist.

b = 20
a = 10
Important Note
When child object is created,
parent constructor is NOT called automatically.

Programmer must call it manually.'''

#another example of calling parent constructor manually
# Example

class A:
    def __init__(self):
        self.a=10

class B(A):
    def __init__(self):
        A.__init__(self)
        self.b=20

class C(B):
    def __init__(self):
        B.__init__(self)
        self.c=30

c1=C()

print(c1.c)
print(c1.b)
print(c1.a)
'''
Structure
A → B → C

Execution

C constructor
   ↓
B constructor
   ↓
A constructor

Output

30
20
10'''
# example Using super() Function

#Instead of writing parent class name, we use super()

class A:
    def __init__(self):
        self.a=10

class B(A):
    def __init__(self):
        super().__init__()
        self.b=20

class C(B):
    def __init__(self):
        super().__init__()
        self.c=30

c1=C()

print(c1.c)
print(c1.b)
print(c1.a)

'''Why super() ?

Cleaner code and better inheritance handling.'''

#Code Before Inheritance (Code Duplication)

#before implementing inheritence 
class Cargo:
    def takeoff(self):
        print("plane is takeoff")
    def fly(self):
        print("plane is flying")
    def land(self):
        print("plane is landing")
    def carryc(self):
        print("plane carry cargo")
class Passengers:
    def takeoff(self):
        print("plane is takeoff")
    def fly(self):
        print("plane is flying")
    def land(self):
        print("plane is landing")
    def carryp(self):
        print("plane carry Passengers")
class Fighter:
    def takeoff(self):
        print("plane is takeoff")
    def fly(self):
        print("plane is flying")
    def land(self):
        print("plane is landing")
    def carryf(self):
        print("plane carry weapons")
c=Cargo()
p=Passengers()
f=Fighter()
c.takeoff()
c.fly()
c.land()
c.carryc()
print("---------------------------------------------------------------------------------------------------------------------------------------")
p.takeoff()
p.fly()
p.land()
p.carryp()
print("---------------------------------------------------------------------------------------------------------------------------------------")
f.takeoff()
f.fly()
f.land()
f.carryf()
print("---------------------------------------------------------------------------------------------------------------------------------------")
'''
Example without inheritance:

Cargo
Passengers
Fighter

All classes contain same methods:

takeoff()
fly()
land()

This creates duplicate code.'''

#Using Inheritance to Remove Duplication

class plane:

    def takeoff(self):
        print("plane is takeoff")

    def fly(self):
        print("plane is flying")

    def land(self):
        print("plane is landing")


class Cargo(plane):

    def carryc(self):
        print("plane carry cargo")


class Passengers(plane):

    def carryp(self):
        print("plane carry Passengers")


class Fighter(plane):

    def carryf(self):
        print("plane carry weapons")
c.takeoff()#----------------|
c.fly()    #                |-----> Inherited methods
c.land()   #----------------|
c.carryc()#specialized methods 
print("---------------------------------------------------------------------------------------------------------------------------------------")
p.takeoff()
p.fly()
p.land()
p.carryp()
print("---------------------------------------------------------------------------------------------------------------------------------------")
f.takeoff()
f.fly()
f.land()
f.carryf()
print("---------------------------------------------------------------------------------------------------------------------------------------")

'''Explanation

Common methods stored in parent class

takeoff
fly
land

Child classes contain special methods

Cargo → carryc()
Passenger → carryp()
Fighter → carryf()'''

#Using pass Keyword
class Animal:

    def eat(self):
        print("animal is eating")

    def sleep(self):
        print("animal is sleeping")

    def breathe(self):
        print("animal is breathing")


class Tiger(Animal):
    pass

class deer(Animal):
    pass

class Monkey(Animal):
    pass

'''Explanation
pass → empty class body

Child classes inherit everything from parent.'''

#Method Overriding
'''
Definition:

Redefining parent method inside child class.

Example:'''

class Animal:
    def eat(self):
        print("animal is eating")
    def sleep(self):
        print("animal is sleeping")
    def breathe(self):
        print("animal is breathing")
    
class Tiger(Animal):
    def eat(self):
        print("Tiger hunts and eats")
class deer(Animal):
    def eat(self):
        print("deer graze and eat")
class Monkey(Animal):
    def eat(self):
        print("Monkey will steal and eat")
t=Tiger()
d=deer()
m=Monkey()

t.eat()
t.sleep()
t.breathe()

d.eat()
d.sleep()
d.breathe()

m.eat()
m.sleep()
m.breathe()

'''
Here:
eat() method of parent is overridden.

'''
#Types of Inheritance

# 1 Single Level
# A → B

# Example:

class A:
    def disA(self):
        print("inside A")

class B(A):
    def disB(self):
        print("inside B")

b1=B()
b1.disB()
b1.disA()

#2 Multiple Inheritance
'''
A
 \
  C
 /
B

Example:'''

class A:
    def disA(self):
        print("inside A")

class B:
    def disB(self):
        print("inside B")

class C(A,B):

    def disC(self):
        print("inside C")

c1=C()

c1.disC()
c1.disB()
c1.disA()


#3 Hierarchical Inheritance
'''
One parent → many children

      A
     / \
    B   C

Example:
'''
class A:
    def disA(self):
        print("inside A")

class B(A):
    def disB(self):
        print("inside B")

class C(A):
    def disC(self):
        print("inside C")

#4 Multilevel Inheritance
'''
A
|
B
|
C
Example:'''
class A:
    def disA(self):
        print("inside A")
class B(A):
    def disB(self):
        print("inside B")
class C(B):
    def disC(self):
        print("inside C")
