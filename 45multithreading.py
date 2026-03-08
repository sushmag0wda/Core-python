#Computer Architecture & Task Execution
'''Task:
A program that is currently running in the system.

Hard Disk:
Permanent storage where all program files are stored.

RAM (Random Access Memory):
When we open/run a program, it is loaded from Hard Disk to RAM.
The program in RAM is called a Process or Task.

Microprocessor (MP):
The CPU that executes instructions of the program stored in RAM
and produces the output.

open() / loading:
Transfers program from Hard Disk → RAM

close() / save():
Transfers updated data from RAM → Hard Disk'''
#Multitasking & Context Switching
'''Multitasking:
Running multiple programs at the same time.

Example:
Programs P1, P2, P3, P4, P5 are stored in Hard Disk and loaded into RAM.

Context Switching:
The CPU quickly switches between processes.

Example:
CPU gives each process small time like 0.25 sec

Timeline Example
P1 → 0.25 sec
P2 → 0.25 sec
P3 → 0.25 sec
P4 → 0.25 sec

Total = 1 second

Because switching is very fast,
it appears that programs run simultaneously.'''
# 2. Threading in Python
# Single Threading
import time

class Demo:

    def PrintNames(self):
        # prints names with delay
        names = ["Rama", "Sita", "Ravana"]
        for i in names:
            print(i)
            time.sleep(4)   # pauses program for 4 seconds

    def Print_Num(self):
        # prints numbers from 0 to 9
        for i in range(10):
            print(i)
            time.sleep(2)   # pauses for 2 seconds

    def add(self):
        # simple addition
        a, b = 10, 20
        z = a + b
        print("sum is", z)

# object creation
d = Demo()

# methods execute one after another
# first PrintNames completes, then Print_Num, then add
d.PrintNames()
d.Print_Num()
d.add()
#Explanation
'''In single threading:
Only one task executes at a time.
Next task starts only after previous task finishes.
'''
#Multi-threading
import time
from threading import Thread   # importing Thread class

class Task1(Thread):

    def run(self):
        # prints names
        names = ["Rama", "Sita", "Ravana"]
        for i in names:
            print(i)
            time.sleep(4)

class Task2(Thread):

    def run(self):
        # prints numbers
        for i in range(10):
            print(i)
            time.sleep(2)

class Task3(Thread):

    def run(self):
        # performs addition
        a, b = 10, 20
        z = a + b
        print(z)

# creating thread objects
t1 = Task1()
t2 = Task2()
t3 = Task3()

# starting threads
# all tasks run simultaneously
t1.start()
t2.start()
t3.start()
#Explanation
'''Multithreading:
Multiple tasks run at the same time.

start() method:
Starts the thread and internally calls run()

Advantage:
Faster execution
Better CPU utilization'''
