# #File Processing in Python
# '''File:
# A container used to store data permanently.

# File Processing:
# Reading data from file
# Writing data to file
# Updating data in file'''

# #File Types
# '''
# Text File
# Stores data in characters
# Example: .txt, .csv

# Binary File
# Stores data in binary format (0s and 1s)
# Example: .jpeg, .mp3, .mp4
# File Modes'''
# '''
# "r"
# Read mode (default)
# Used to read data from file

# "w"
# Write mode
# Overwrites existing file content

# "a"
# Append mode
# Adds new data to existing file

# "rb"
# Read binary file

# "wb"
# Write binary file
# File Pointer Methods'''

# '''tell()
# Returns the current position of the file pointer.

# seek()
# Moves the file pointer to a specific location.
# '''
# #Example

# f = open("data.txt","r")

# print(f.tell())   # shows pointer position

# f.seek(5)         # moves pointer to 5th position

# #4. Serialization (Pickling)
# '''# Serialization (Pickling):
# # Saving a Python object into a file.

# # Module used:
# # pickle

# # Method:
# # pickle.dump()'''

# #Serialization Example

# import pickle
# # Employee class
# class Employee:

#     def __init__(self, name, age, addr, mob):
#         # storing employee details
#         self.ename = name
#         self.eage = age
#         self.eaddr = addr
#         self.emob = mob

#     def disp(self):
#         # displaying employee details
#         print(self.ename, self.eage, self.eaddr, self.emob)

# # creating object
# e = Employee("Rama", 25, "Bang", 9999)

# # opening file in binary write mode
# f = open("names.txt", "wb")

# # storing object into file
# pickle.dump(e, f)

# # closing file
# f.close()

# #Deserialization (Unpickling)

# '''Deserialization:
# Reading object from file and recreating it.

# Method:
# pickle.load()

# Example'''

# import pickle

# # opening file in binary read mode
# f = open("names.txt", "rb")

# # loading object from file
# e = pickle.load(f)

# print("object Retrieved from the file")

# # calling method
# e.disp()

# # closing file
# f.close()

# '''
# file I/O in python
# python can be used to perform operation on a file 
 
# types of file
# 1. text file: txt,docs,csv
# 2. binary file: jpeg,mp3,mp4

# open,read, and close files

# we have to open a file before reading or writingg

# syntax:
# f=open("filename","mode")

# '''
f=open("data.txt","r")
data=f.read()
print(data)
print(type(data))
#f.close()

'''
modes
r: read mode(default) :open for reading
w: write mode         :open for writing,truncate the file first
x: create mode        :create a new file and open it for writing
a: append mode        :open for writing,append to the end of file if it exists
b: binary mode        :open in binary mode
t: text mode(default) :open in text mode
+: update mode        :open a disk file for updating(reading and writing)
'''
#reading a file
data=f.read()     #reads the entire file at once
print(data)
data=f.readline() #reads one line at a time
print(data)
data=f.read(5)  #reads 5 characters at a time
print(data)

#writing to a file

#write mode
#write mode is used to write data to a file. If the file already exists, it will overwrite the existing content. If the file does not exist, it will create a new file.
f=open("demo.txt","w")  #open file in write mode, if file does not exist it will be created
f.write("this is a new line")
f.close()

f1=open("demo.txt","r") #open file in read mode
res=f1.read()
print(res)
f1.close()


#writing into a non existing file
file=open("sample.txt","w") 
file.write("hello world")
file.close()

file1=open("sample.txt","r")
data=file1.read()
print(data)
file1.close()

#append mode
#append mode is used to add new data to the end of the file without overwriting existing content
f2=open("demo.txt","a") #open file in append mode
f2.write("\nthis is an appended line")
f2.close()
f3=open("demo.txt","r") #open file in read mode
res=f3.read()
print(res)
f3.close()

f=open("demo.txt","r+") #open file in update mode
f.write("bsc")
print(f.read())
f.close()

'''
mode|what it does                |where it starts writing|if file does not exist |turncate file|
r+  |open for reading and writing|beginning of the file  | it raises an error.   | no          |
w+  |open for reading and writing|beginning of the file  | it creates a new file.| yes         |
a+  |open for reading and append |end of the file        | it creates a new file.| no          |

'''

#with Syntax
with open("demo.txt","r") as f: #open file in read mode
    data=f.read()
    print(data)

with open("demo.txt","w") as f1:
    f1.write("i am sushma gowda")
    
#deleting a file
'''
using the os module
module(like a code library) is a file writtrn by another programmer that generally has a functions we can use

'''
import os
os.remove("sample.txt") #deletes the file demo.txt

#practice
# This code demonstrates file I/O operations in Python. It writes a string to a file, reads the content, replaces certain words
'''with open("practice.text","w") as f:
    f.write("hi everyone\nwe are learning fileI/O\nusing java.\nI like programming in java")
    
with open("practice.text","r") as f:
    data = f.read()
    data = data.replace("java","python")
    print(data)
with open("practice.text","w") as f:
    f.write(data)'''

#program to find if the word is present in the file
'''with open("practice.text","r") as f:
    data= f.read()
    print(data.find("learning"))'''

#to find the line number of the word in the file
'''def check():
    word="learning"
    data=True
    line_no=1
    with open("practice.text","r") as f:
        while data:
            data=f.readline()
            if word in data:
                print(line_no)
                return
            line_no+=1
    return -1
print(check())'''

#program to find the even numbers in the file without inbuilt functions
'''def even():
    with open("practice.text","r") as f:
        data = f.read()
        print(data)
        num=""
        for i in range(len(data)):
            if data[i]==",":
                #print(int(num))
                if int(num)%2==0:
                    print(num)
                num=""              
            else:
                num+=data[i]
        if int(num)%2==0:
            print(num)
even()'''

#program to find the even numbers in the file using inbuilt functions(split)
def evenn():
    with open("practice.text","r") as f:
        data = f.read()
        print(data)
        nums = data.split(",")
        for num in nums:
            if int(num)%2==0:
                print(num)
evenn()