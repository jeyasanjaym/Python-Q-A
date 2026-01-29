#a = list(map(int, input("ENter the number").split()))
#b = set(a)
#print(b)

nums = list(map(int, input("ENter the number").split()))
result =[]
for num in nums:
    if num not in result:
        result.append(num)
print(result)