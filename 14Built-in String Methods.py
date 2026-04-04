# Built-in String Methods
# 🔹 Strip Methods

# Removes spaces.

s = "   Hello   "

print(s.lstrip())   # Removes leading spaces  op: "Hello   "
print(s.rstrip())   # Removes trailing spaces op: "   Hello"
print(s.strip())    # Removes both sides op: "Hello"

# 🔹 split() Method

# Converts string into list.

text = "Rama is sleeping"

print(text.split()) #OP: ['Rama', 'is', 'sleeping']

# Using Custom Delimiter

data = "apple,banana,grapes"

print(data.split(","))
# ['apple', 'banana', 'grapes']

# -----------------------------------
# REPLACE
# -----------------------------------

s = "rama is studing"
new = s.replace("is", "was")
print(new)          # rama was studing