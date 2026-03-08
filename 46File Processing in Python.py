#File Processing in Python
'''File:
A container used to store data permanently.

File Processing:
Reading data from file
Writing data to file
Updating data in file'''
#File Types
'''Text File
Stores data in characters
Example: .txt, .csv

Binary File
Stores data in binary format (0s and 1s)
Example: .jpeg, .mp3, .mp4
File Modes'''
'''
"r"
Read mode (default)
Used to read data from file

"w"
Write mode
Overwrites existing file content

"a"
Append mode
Adds new data to existing file

"rb"
Read binary file

"wb"
Write binary file
File Pointer Methods'''

'''tell()
Returns the current position of the file pointer.

seek()
Moves the file pointer to a specific location.
'''
#Example

f = open("data.txt","r")

print(f.tell())   # shows pointer position

f.seek(5)         # moves pointer to 5th position

#4. Serialization (Pickling)
'''# Serialization (Pickling):
# Saving a Python object into a file.

# Module used:
# pickle

# Method:
# pickle.dump()'''

#Serialization Example
import pickle

# Employee class
class Employee:

    def __init__(self, name, age, addr, mob):
        # storing employee details
        self.ename = name
        self.eage = age
        self.eaddr = addr
        self.emob = mob

    def disp(self):
        # displaying employee details
        print(self.ename, self.eage, self.eaddr, self.emob)

# creating object
e = Employee("Rama", 25, "Bang", 9999)

# opening file in binary write mode
f = open("names.txt", "wb")

# storing object into file
pickle.dump(e, f)

# closing file
f.close()

#Deserialization (Unpickling)

'''Deserialization:
Reading object from file and recreating it.

Method:
pickle.load()

Example'''

import pickle

# opening file in binary read mode
f = open("names.txt", "rb")

# loading object from file
e = pickle.load(f)

print("object Retrieved from the file")

# calling method
e.disp()

# closing file
f.close()