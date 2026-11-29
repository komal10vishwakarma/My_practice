# Q3. Count different types of characters (String)
# Write a Python program to count vowels, consonants, digits, spaces and special characters in a given string.

# Input:
# Hello World 123!


# Expected Output:
# Vowels: 3
# Consonants: 7
# Digits: 3
# Spaces: 2
# Special Characters: 1


# Hint: Traverse each character and identify its type using conditions and string methods.

input=input("enter the string here..").upper()
v=0
con=0
digit=0
spaces=0
special=0
for i in input:
    if i in 'AEIOU':
        v=v+1
    elif i>='A' and i<='Z':
        con=con+1
    elif i>='0' and i<='9' :
        digit=digit+1
    elif i==" " :
        spaces=spaces+1
    
    else:
        special=special+1
print("Vowels:",v)
print("Consonants:",con)
print("Digits:",digit)
print("Spaces:",spaces)
print("Special Characters:",special)    
