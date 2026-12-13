# Reverse A String
str = input("Enter a String: ")
rev = ""
for i in range(len(str)-1, -1 , -1):
    rev+= str[i]
print("Reverse String is: ",rev)