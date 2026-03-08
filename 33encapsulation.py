#encapsulation
'''-encapsulation refers to providing the controlled accsess to the private variable or private member of the class
-we can implement encapsulation by using setter and getter method 
-setter methos is used to set the variable for the private method of class
-getter method is used to get the value from the private variable of the class
-encapsulation is also reffered to as data binding but not data hiding'''

# Encapsulation Implementation Methods

# There are 3 ways to implement encapsulation in Python.
'''
1️⃣ Manual Getter and Setter

We manually create setdata() and getdata() methods.

Example'''
class Book:

    def __init__(self, value):
        self.__pages = value

    def setdata(self, value):
        if(value > 0):
            self.__pages = value

    def getdata(self):
        return self.__pages


b1 = Book(100)

b1.setdata(149)

r1 = b1.getdata()

print(r1)   # 149
'''
Explanation
__pages → private variable
setdata() → setter method
getdata() → getter method

Validation is done:

if(value > 0)

So negative values are ignored.'''

#2️⃣ Using property() Function

'''Python provides property() built-in function.

Syntax

property(getter, setter)
Example'''
class Student:

    def __init__(self):
        self.__name = ""

    def getter(self):
        return self.__name

    def setter(self, value):
        self.__name = value

    getset = property(getter, setter)


s1 = Student()

s1.getset = "Rama"

print(s1.getset)   # Rama

'''Explanation

Instead of calling methods like:

s1.setter("Rama")

We write:

s1.getset = "Rama"

So it looks like a variable but internally calls a method.
'''
#3️⃣ Using @property Decorator

'''This is the modern Pythonic way.

Example'''
class Student:

    def __init__(self):
        self.__name = ""

    @property
    def dataAccess(self):
        return self.__name

    @dataAccess.setter
    def dataAccess(self, value):
        self.__name = value


s1 = Student()

s1.dataAccess = "Rama"

print(s1.dataAccess)   # Rama
'''
Explanation
@property → getter
@dataAccess.setter → setter

Now we can access like a normal variable.

4. Summary Table
| Method               | Access Style           | Example         |
| -------------------- | ---------------------- | --------------- |
| Manual Getter/Setter | Method call            | `obj.getdata()` |
| property() function  | Property object        | `obj.getset`    |
| @property decorator  | Direct variable access | `obj.name`      |

✅ Most recommended method in Python

@property decorator

because it is cleaner and more Pythonic.'''