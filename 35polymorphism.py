#Polymorphism
#polymorphism means many forms
#it means one object performing multiple actions
#one name many behaviour
class Dog:
    def sound(self):
        print("Bark")
class Cat:
    def sound(self):
        print("Meow")
d = Dog()
c = Cat()
d.sound()
c.sound()

class Plane:

    def takeoff(self):
        print("Plane is takeoff")

    def fly(self):
        print("Plane is flying")

    def land(self):
        print("Plane is landing")

class Cargo(Plane):

    def takeoff(self):
        print("Cargo is takeoff")

    def fly(self):
        print("Cargo is flying")

    def land(self):
        print("Cargo is landing")

class Passenger(Plane):

    def takeoff(self):
        print("Passenger is takeoff")

    def fly(self):
        print("Passenger is flying")

    def land(self):
        print("Passenger is landing")    

class Fighter(Plane):

    def takeoff(self):
        print("Fighter is takeoff")

    def fly(self):
        print("Fighter is flying")

    def land(self):
        print("Fighter is landing")

c = Cargo()
p = Passenger()
f = Fighter()

def allowPlanes(ref):
    ref.takeoff()
    ref.fly()
    ref.land()

allowPlanes(c)  
allowPlanes(p)
allowPlanes(f)

#invoking parent class method during the overriding
class A:
    def display(self):
        print("Inside A")
class B(A):
    def display(self):
        print("inside B")
class C(B):
    def display(self):
        print("inside C")
class D(C):
    def displayD(self):
        A.display(self)
        B.display(self)
        C.display(self)
d1=D()
d1.displayD()