#example to show the overriding of functions when we import two modules having same function name

# newprog.py
from prg10 import *
from prg11 import *

fun1()  #op inside fun1 in prog2
fun2()  #op inside fun2 in prog2

fun1() #op inside fun1 in prog2
fun2() #op inside fun2 in prog2

print("=================================================================================")
#to avoid this we can use aliasing to import the modules with different names and then call the functions using the module name as prefix.
import prg10
import prg11

prg10.fun1()  
prg10.fun2()

prg11.fun1()
prg11.fun2()