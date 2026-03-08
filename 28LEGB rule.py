# LEGB rule
# L - Local variable
# E - Enclosing variable (nonlocal)
# G - Global variable
# B - Built-in variable


# example of LEGB rules
# to know the scope of variable

a = 10  # global variable

def fun1():
    # a = 100  # enclosing variable
    
    def fun2():
        # a = 1000  # local variable
        print(a)
    
    fun2()

fun1()