#is a relationship
'''
person--->(is a)-->employee
animal--->(is a)-->dog
fruit--->(is a)-->apple

car--->(is a)-->radio is not correct because car is not a radio.
'''

# Has-A Relationship
'''During the inheritence, when the classes are related we need to check weather the is-a relationship is established in
between the classes.So when they are not establishing the is-a relationship ,as a programmer we need to establish as a 
relationship in between the classes with the help of delegation model'''
#deligation model:
# the process of creating the object of one class inside another class is reffered to as delegation model

# Used when classes are not "is-a" related

class Radio:
    def turnon(self,X):
        if(X==1):
            print("Radio is on")
        else:
            print("Radio is off")
class car:
    def __init__(self,min,max):
        self.min=min
        self.max=max
        self.r=Radio()

c=car(60,120)
print(c.min)
print(c.max)
c.r.turnon(1)
c.r.turnon(2)
'''
Explanation
Car class has a Radio object as an attribute.
Car can use Radio's methods.
Car is not a Radio, but it has a Radio.
This is a Has-A relationship.'''



#implementation of Has-a relationship
#Has-a relationship can be implemented using delegation model
#it consists of 2 things
            #composition/composed obj
            #aggregation/aggregate obj

#composed object: All the object which cannot exixt without main object is called composed object
#Aggregate object: All the object which can exixt without main object is called Aggregate object
'''
                     MAN[main]
                        |
                -----------------
                |               |
        heart[composed]      Mobile[aggregate]

'''
#implementation of Composed object
#in UML diagram composed class is represented by filled  diamond
#Note all composed object must be created as a instance variable in the class of main object 

class OS:
    def __init__(self):
        self.status=True
        print("os is ready")
    def getOS(self):
        print("os is still executing")
class Mobile:
    def __init__(self,Name):
        self.mname=Name
        self.o=OS()
        print("mobile is ready")
        print("Os is intalled")
m=Mobile("Vivo")
print(m.mname)
print(m.o.status)
m.o.getOS()
del m  #deleting mobile object
print("after deleting")
# print(m.mname) #error because mobile object is deleted
# print(m.o.status) #error because mobile object is deleted
# m.o.getOS() #error because mobile object is deleted


#implementation of aggregate object

#note-  in case of aggregation,the aggregate object must be passed as a parameter to one of the method in the class of main object
class charger:
    def __init__(self,name):
        self.cname=name
        print("charger is ready")
    def getcharger(self):
        print("Charger is used for charging")
class mobile:
    def __init__(self,name):
        self.mname=name
        self.c1=" "
        print("mobile is ready")
    def hasmobile(self,x):
        self.c1=x
        print("both mobile and charger connected")
m=mobile("vivo")
charge=charger("vivo's charger")
m.hasmobile(charge)
print(m.mname)
print(m.c1.cname)
m.c1.getcharger()
del m
# print("after deleting") 
# print(m.mname) #error because mobile object is deleted
# print(m.c1.cname) #error because mobile object is deleted
# m.c1.getcharger() #error because mobile object is deleted
print(charge.cname)
charge.getcharger()
        
#combining both composed and aggregate object

class car:
    def __init__(self,name):
        self.cname=name
        print("car is ready")
    def getcar(self):
        print("car is used for driving")
class heart:
    def __init__(self):
        self.status=True
        print("heart is ready")
    def getheart(self):
        print("heart is waiting")
class person:
    def __init__(self,name):
        self.pname=name
        self.h=heart()
        self.c1=" "
        print("person is ready")
    def hasperson(self,c):
        self.c1=c
        print("person is using car for long drive")
p=person("rama")
ca=car("Thar")
p.hasperson(ca)
print(p.pname)
print(p.h.status)
print(p.c1.cname)
p.c1.getcar()
p.h.getheart()
del p
print("after deleting")
print(p.h.status)
p.h.getheart()
print(ca.cname)
ca.getcar()


'''
Composition vs Aggregation

| Feature    | Composition            | Aggregation    |
| ---------- | ---------------------- | -------------- |
| Dependency | Strong                 | Weak           |
| Lifetime   | Depends on main object | Independent    |
| Example    | Person-Heart           | Mobile-Charger |
'''
