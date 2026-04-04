#example for global variable
a=10#global variable stored in global space but actually stored in heap segment

def fun1():
    print(a) #op-10
    b=20
    print(b)
def fun2():
    print(a) #op-10
    c=30
    print(c)
print(a) #op-10
fun1()
print(a) #op-10
fun2()
print(a) #op-10


#To change local variables into global using global keyword
a=10
def fun1():
    global a #changing the value of global a
    a=100
    print(a) #op-100
    b=20
    print(b)
def fun2():
    global a#changing the value of global a
    a=1000
    print(a) #op-1000
    c=30
    print(c)
print(a) #op-10
fun1()
print(a) #op-100
fun2()
print(a) #op-1000