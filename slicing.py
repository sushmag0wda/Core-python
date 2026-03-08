

#copy m
#file processing
#write
'''print("enter the filename with extension")
fname=input()
fptr=open(fname,"w")
for i in range(5):
    print("enter the name")
    data=input()
    fptr.write(data+"\n")
fptr.close()
print("5 names are written to text file")'''
#append
''''print("enter the filename with extension")
fname=input()
fptr=open(fname,"a")
for i in range(5):
    print("enter the name")
    data=input()
    fptr.write(data+"\n")
fptr.close()
print("5 names are written to text file")'''

##WAP to collect the details of the employee and store each employee details in a single line
'''print("enter the filename with extension")
fname=input()
fptr=open(fname,"a")
for i in range(5):
    eid=input("eneter the eid")
    ename=input("eneter the ename")
    edes=input("eneter the edes")
    esal=input("eneter the esal")
    eadd=input("eneter the eadd")
    fptr.write(eid+"\t"+ename+"\t"+edes+"\t"+esal+"\t"+eadd+"\n")
fptr.close()
print("5 rows are inserted")'''

#single thread 
'''import time
class Demo:
    def print_Names(self):
        names = ["Rama", "Krishna", "Arjuna"]
        for data in names:
            print(data)
            time.sleep(2)

    def print_Num(self):
        for i in range(10):
            print(i)
            time.sleep(2)

    def sum(self):
        a = 20
        b = 30
        c = a + b 
        print("The sum is ", c)
        time.sleep(2)

d = Demo()
d.print_Names() 
d.print_Num()
d.sum()'''

#multi threading
'''from threading import Thread
import time

class Task1(Thread):
    def run(self):
        names = ["Rama", "Krishna", "Arjuna"]

        for data in names:
            print(data)
            time.sleep(2)

class Task2(Thread):
    def run(self):

        for i in range(10):
            print(i)
            time.sleep(2)

class Task3(Thread):
    def run(self):
        a = 20
        b = 30
        c = a+b
        print("The sum is: ", c)
        time.sleep(2)

t1 = Task1()
t2 = Task2()
t3 = Task3()

t1.start()
t2.start()
t3.start()'''


'''from threading import Thread, Lock
import time
class task1(Thread):
    def run(self):
        with Lock():
            for i in range(0,100,2):
                print("even: ",i)
                time.sleep(1)
class task2(Thread):
    def run(self):
        with Lock():
            for i in range(1,100,2):
                print("odd: ",i)
                time.sleep(1)
t1=task1()
t2=task2()
t1.start()
t2.start()
t1.join()
t2.join()
print("End of program")'''

'''import time
from threading import Thread, Condition
condition = Condition()
turn="even"
class A(Thread):
    def run(self):
        global turn
        for i in range(0,20,2):
            with condition:
                while turn!="even":
                    condition.wait()
                print("Even: ",i)
                time.sleep(1)
                turn="odd"
                condition.notify()
class B(Thread):
    def run(self):
        global turn
        for i in range(1,20,2):
            with condition:
                while turn!="odd":
                    condition.wait()
                print("Odd: ",i)
                time.sleep(1)
                turn="even"
                condition.notify()

a=A()
b=B()
a.start()
b.start()
a.join()
b.join()
print("Program ended!")'''

