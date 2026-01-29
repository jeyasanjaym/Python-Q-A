#count the vowels
char = input("type the input: ")
count = 0
for ch in char:
    if ch in "aeiouAEIOU":
        count = count+1
print(count)
