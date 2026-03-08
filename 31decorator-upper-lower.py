# Program: String Uppercase Converter using Decorator

def Print_msg():                     # Print_msg function (assume address = 1000)
    Str = input("Enter a string: ")
    return Str

def outer(ptr1):                     # outer function (assume address = 2000)
    print("entering outer")

    def inner():                     # inner function (assume address = 3000)
        print("entering inner")

        ref = ptr1                   # ref stores address of Print_msg (1000)

        str1 = ref()                 # calling Print_msg() through ref
        str2 = str1.upper()          # converting string to uppercase
        print(str2)

        print("leaving inner")

    return inner                     # returning inner function


# ---------------- EXECUTION ----------------

ptr1 = Print_msg                     # ptr1 → 1000

ptr2 = outer(ptr1)                   # calling outer
                                     # entering outer
                                     # returns inner → 3000
                                     # ptr2 → 3000

print("calling inner")

ptr2()                               # calling inner()

print("end")


'''
EXECUTION FLOW (with dummy addresses)

Print_msg  → 1000
outer      → 2000
inner      → 3000

Step 1:
ptr1 = Print_msg
ptr1 → 1000

Step 2:
ptr2 = outer(ptr1)

outer(1000)
    entering outer
    return inner (3000)

ptr2 → 3000

Step 3:
ptr2()

inner()
    entering inner

    ref = ptr1
    ref → 1000

    ref() → Print_msg()

    user input → hello

    str2 = "HELLO"

    print HELLO
    leaving inner

Step 4:
print("end")


FINAL OUTPUT

entering outer
calling inner
entering inner
Enter a string: hello
HELLO
leaving inner
end
'''