# Actual vs Formal Parameters

# Demonstrating parameter passing in Python
#actual parameters and formal parameters
#actual parameters are the values passed to the function
#formal parameters are the variables defined in the function signature
#if any variable which occurs in the method calling is called actual parameter
#and the variable which occurs in the method definition is called formal parameter

class demo:
    def display(self,x,y):#formal parameters
        temp =x
        x=y
        y=temp
        #no return statement

d1=demo()
a=10
b=20
print(a)
print(b)
d1.display(a,b) #actual parameters are passed
print(a)  # Output: 10 (a remains unchanged)
print(b)  # Output: 20 (b remains unchanged)

#✔ Python uses call by object reference.