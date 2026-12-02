str = input("Enter A String: ").lower()
vowels = 0
consonents = 0
for ch in str:
    if ch.isalpha():
        if ch in "aeiou":
            vowels+=1
        else:
            consonents+=1
print("Vowels =",vowels)
print("Consonents =",consonents)