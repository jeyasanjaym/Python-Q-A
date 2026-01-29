a = input("ENter the number: ")
found = False
for char in a:
    if a.count(char) == 1:
        print("the value is",char)
        found = True
        break
if not found:
    print("The value is not found")

