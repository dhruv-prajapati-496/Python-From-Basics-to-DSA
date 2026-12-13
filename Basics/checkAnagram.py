# Check Anagram
s1 = input("Enter String 1: ")
s2 = input("Enter String 2: ")
print("Anagram" if (sorted(s1)==sorted(s2)) else "Not Anagram")