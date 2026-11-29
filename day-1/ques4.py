# Q4. Reverse each word in a sentence (String)
# Write a Python program that reverses every word in a sentence without changing the order of the words.

# Input:
# Python is easy to learn


# Expected Output:
# nohtyP si ysae ot nrael


# Hint: Separate the sentence into individual words, reverse each word and combine them again

input=input("enter the string here...").split()
rev=""
for i in input:
        rev=rev+i
print(rev,end="")

    

