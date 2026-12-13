# Remove Duplicates from a string
str = input("Enter a String: ")
result = ""
for ch in str:
    if ch not in result:
        result += ch
print(result)