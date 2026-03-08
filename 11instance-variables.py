'''
Instance Variables

Instance variables are unique for each object.

Each object has its own copy.

✅ Ways to Declare Instance Variables
🔹 1. Inside Constructor (__init__)
'''
class Demo:

    def __init__(self):
        self.x = 10


d1 = Demo()
print(d1.x)
'''
✔ Most common way

🔹 2. Inside Instance Method
'''
class Demo:

    def set_value(self):
        self.y = 20


d1 = Demo()
d1.set_value()
print(d1.y)
'''
🔹 3. Outside the Class (Using Object Reference)
'''
class Demo:
    pass


d1 = Demo()
d1.z = 30
print(d1.z)
'''
✅ Accessing Instance Variables
🔹 Inside Class

Use self

'''
class Demo:

    def __init__(self):
        self.a = 100

    def display(self):
        print(self.a)


d1 = Demo()
d1.display()
'''
🔹 Outside Class

Use object reference
'''
print(d1.a)
'''
'''