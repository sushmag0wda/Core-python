# LEGB rule
# L - Local variable
# E - Enclosing variable (nonlocal)
# G - Global variable
# B - Built-in variable


# example of LEGB rules
# to know the scope of variable

from math import pi
#pi=10 # global variable
def fun3():
    # pi=11 # enclosing variable
    def fun4():
        # pi=12 # local variable
        print(pi)
    fun4()
fun3()

