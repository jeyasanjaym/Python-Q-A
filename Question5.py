a = list(map(int, input("Enter the input: ").split()))
b = list(map(int, input("Enter the input: ").split()))
result ={}
for i in range(len(a)):
    result[a[i]]=b[i]

print(result)

sum = dict(zip(a,b))
print(sum)

