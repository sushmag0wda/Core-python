'''5️⃣ Loops and range() Function

Loops repeat code multiple times.

🔹 The for Loop
✅ range(stop)

Starts from 0.

for i in range(5):
    print(i)

Output:

0 1 2 3 4
✅ range(start, stop)
for i in range(5, 11):
    print(i)

Output:

5 6 7 8 9 10
✅ range(start, stop, step)
for i in range(1, 10, 2):
    print(i)

Output:

1 3 5 7 9
🔹 Iterating Over Collections
Loop through String:
for i in "Raja":
    print(i)

Output:

R
a
j
a
Using end=" "
for i in "Raja":
    print(i, end=" ")

Output:

R a j a
🔹 The while Loop

Repeats as long as condition is True.

Logic:

Start → Check Condition → Execute → Update → Repeat

Example:
i = 1

while i <= 5:
    print(i)
    i += 1

Output:

1 2 3 4 5
⚠ Infinite Loop Example
i = 1

while i <= 5:
    print(i)

❌ This never updates i → Infinite loop

'''