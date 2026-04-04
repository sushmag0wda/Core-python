s=lambda a,b:a+b
print(s(2,3)) # Output: 5

s1=lambda n:n*n
print(s1(4)) # Output: 16

l1=filter(lambda n:n%2==0, [10,11,12,13,14])
print(list(l1)) # Output: [10, 12, 14]

l2=list(filter(lambda n:n%2==0, [10,11,12,13,14]))
print(l2) # Output: [10, 12, 14]

l3=list(map(lambda n:n+10, [10,11,12,13,14]))
print(l3) # Output: [20, 21, 22, 23, 24]
