a = input("Enter the value: ")

s = a.replace(" ", "")

if s == s[::-1]:
    print("palindrome")
else:
    print("Not a palindrome")