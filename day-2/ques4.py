# Q4. Remove vowels (String)
# Remove all vowels from a given string without changing the order of other characters.

# Input:
# Hello Python


# Expected Output:
# Hll Pythn


# Hint: Create a new string containing only non-vowel characters.

s=input("enter the string here...")
x=""
y=""
for i in s:
    if i in 'aeiou':
        y=y+i
    else:
        x=x+i
print("output",x)

