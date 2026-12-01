# Q5. Find common elements (Set)
# Find the unique common elements between two lists. Display the result as a sorted list.

# Input:
# A = [1, 2, 2, 3, 5]
# B = [2, 3, 3, 4, 6]



# Expected Output:
# [2, 3]



# Hint: Think about the set operation that returns elements present in both collections.

l1=list(map(int,input("enter the elemets of L1...").split()))
l2=list(map(int,input("enter the elemets of L2...").split()))
c=list(set(l1)&set(l2))
print(c)
