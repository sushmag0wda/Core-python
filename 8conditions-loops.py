'''
#Conditional Statements

Used for decision making.
'''
#✅ if Statement
age = 18
if age >= 18:
    print("Eligible to vote")

#✅ if-elif-else
marks = 75
if marks >= 90:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")
    '''

✔ if → First condition
✔ elif → Multiple conditions
✔ else → Default case

'''
'''

🟢 Multiples Logic (FizzBuzz Variant)
✅ Problem Statement

For numbers from 1 to 20:
| Condition                | Output          |
| ------------------------ | --------------- |
| Multiple of 3 only       | PENTA-GON       |
| Multiple of 5 only       | SPACE           |
| Multiple of both 3 and 5 | PENTAGONSPACE   |
| Neither                  | Print number    |

Neither	Print number
✅ Correct Code
# -----------------------------------
# FIZZBUZZ VARIANT
# -----------------------------------
'''
for i in range(1, 21):

    if i % 3 == 0 and i % 5 == 0:
        print("PENTAGONSPACE")

    elif i % 3 == 0:
        print("PENTA-GON")

    elif i % 5 == 0:
        print("SPACE")

    else:
        print(i)
'''
🧠 Important Logic

✔ Always check multiple of both first
Because 15 is divisible by 3 and 5.

If you check 3 first, 15 will print PENTA-GON (wrong).

📌 Sample Output
1
2
PENTA-GON
4
SPACE
PENTA-GON
7
8
PENTA-GON
SPACE
11
PENTA-GON
13
14
PENTAGONSPACE
'''