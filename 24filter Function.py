'''filter() Function
🔹 Definition

The filter() function extracts specific elements from an iterable based on a condition.

🔹 Syntax
filter(function_name, iterable)

🔹 Example: Print Even Numbers'''
#Using Normal Function
def even(num):
    return num % 2 == 0

L = [10, 11, 12, 13, 14]

result = list(filter(even, L))
print(result) #Output: [10, 12, 14]

#🔹 Using Lambda with filter()
L = [10, 11, 12, 13, 14]

result = list(filter(lambda n: n % 2 == 0, L))
print(result)
'''#🔹 How filter Works

Input:

[10, 11, 12, 13, 14]

Condition:

n % 2 == 0

Output:

[10, 12, 14]

✔ Extracts specific values
✔ Does NOT modify values'''