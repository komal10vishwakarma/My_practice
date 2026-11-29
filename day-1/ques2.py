# Q2. Remove duplicate elements (List)
# Write a Python program to remove duplicate elements from a list without changing the original order of elements.

# Input:
# [10, 20, 10, 30, 20, 40, 50, 30]



# Expected Output:
# [10, 20, 30, 40, 50]


# Hint: Create an empty list and check whether an element already exists before adding it.

# Restriction: Do not use set().

l=list(map(int,input("enter the elements here..").split()))
empty=[]
for i in l:
    if i not in empty:
        empty.append(i)
print(empty)