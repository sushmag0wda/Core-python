'''🔹 String Interning

🔹 What is String Interning?

String Interning means:

👉 Python stores only one copy of identical string literals in memory.
👉 If two variables have the same string literal, they may point to the same memory location.

This is done to save memory and improve performance.

✅ Example 1: Simple String Literal (Interning Happens)
'''
str1 = "Hello"
str2 = "Hello"

print(id(str1))
print(id(str2))
print(str1 is str2)
'''
Output:
Same memory address
True
Why?

Because both are string literals written directly in code.
Python stores "Hello" only once in memory.

So:

str1  ──► "Hello"
str2  ──► "Hello"

Both point to the same object.

❗ Example 2: Created at Runtime (Interning May NOT Happen)
'''
str1 = "Hello"
str2 = "".join(["He", "llo"])

print(id(str1))
print(id(str2))
print(str1 is str2)
'''
Output:
Different memory address
False
Why?

Because "".join(["He", "llo"]) creates a new string object at runtime.

Even though values are equal:

print(str1 == str2)   # True

But:

print(str1 is str2)   # False

👉 == checks value
👉 is checks memory location

🔹 Example 3: Small Strings vs Large Strings
Small Strings (Usually Interned)
a = "Python"
b = "Python"

print(a is b)   # True
Large Strings (Sometimes Not Interned Automatically)
'''
a = "This_is_a_very_long_string_example"
b = "This_is_a_very_long_string_example"
print(a is b)
'''
Sometimes True, sometimes False (depends on Python optimization).

🔹 Forcing Interning Using sys.intern()

Python provides a way to force interning.

import sys

str1 = sys.intern("Hello World")
str2 = sys.intern("Hello World")

print(str1 is str2)   # True

Now Python guarantees both use same memory.

🔹 Memory Diagram Explanation

Without interning:

str1 ──► "Hello"
str2 ──► "Hello"
(two separate objects)

With interning:

str1 ─┐
      ├──► "Hello"
str2 ─┘
(one object shared)
🔹 Important Interview Point

✔ == → checks value
✔ is → checks memory location
✔ Interning mainly applies to string literals
✔ Runtime-created strings may not be interned

🔥 Quick Comparison
x = "abc"
y = "abc"
print(x == y)  # True
print(x is y)  # True

x = "".join(["a","b","c"])
y = "".join(["a","b","c"])
print(x == y)  # True
print(x is y)  # False

🧠 One-Line Definition (Exam Ready)

String Interning is a memory optimization technique where Python stores only one copy of identical immutable string literals and reuses it.
'''
#🐍 String Interning (Memory Check)
# -----------------------------------
# STRING INTERNING
# -----------------------------------

str1 = "rama"
str2 = "sita"
str3 = "ravana"
str4 = "rama"
str5 = "rama"
str6 = "sita"
str7 = "ravana"

print(id(str1))
print(id(str4))   # Same ID → Interned
print(id(str5))   # Same ID → Interned

print(id(str2))
print(id(str6))   # Same ID → Interned

print(id(str3))
print(id(str7))   # Same ID → Interned

#👉 Identical string literals share memory.