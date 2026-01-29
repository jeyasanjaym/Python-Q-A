arr = list(map(int, input("Enter the number: ").split()))
max = arr[0]
for i in arr:
    if i>max:
        max = i
    
print(max)
            