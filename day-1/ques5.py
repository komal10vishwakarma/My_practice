# Q5. Count element frequency (Dictionary)
# Write a Python program to count how many times each element appears in a list and store the result in a dictionary.

# Input:
# ["apple", "banana", "apple", "mango", "banana", "apple"]

# Expected Output:
# {
#     "apple": 3,
#     "banana": 2,
#     "mango": 1
# }

# Hint: Use the element as a dictionary key and its frequency as the value.

# Restriction: Do not use Counter() or count().

l=list((input("enter the list element here").split()))
d={}
for i in l:
    d[i]=d.get(i,0)+1

print(d)