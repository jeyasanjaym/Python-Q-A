def is_anagram(str1,str2):
    str1=str1.replace(" ","").lower()
    str2=str2.replace(" ","").lower()

    return sorted(str1) == sorted(str2)

word1 = input("Enter word one: ")
word2 = input("Enter word two: ")

if is_anagram(word1, word2):
    print("anagram")
else:
    print("Not a anagram")