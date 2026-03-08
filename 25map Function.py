'''map() Function
🔹 Definition

The map() function applies a function to every element of an iterable and returns updated values.

🔹 Syntax
map(function_name, iterable)

🔹 Example: Add 10 to Each Number
'''
#Using Normal Function
def add10(data):
    return data + 10

L = [10, 11, 12, 13, 14]

result = list(map(add10, L))
print(result) # op [20, 21, 22, 23, 24]

#🔹 Using Lambda with map()

L = [10, 11, 12, 13, 14]

result = list(map(lambda n: n + 10, L))
print(result)

'''
🔥 Difference Between filter() and map()
| filter()                   | map()                  |
| -------------------------- | ---------------------- |
| Extracts specific elements | Modifies all elements  |
| Returns selected values    | Returns updated values |
| Uses condition             | Uses transformation    |


Example:

Input: [10, 11, 12, 13, 14]

filter → [10, 12, 14]
map → [20, 21, 22, 23, 24]'''