# Q1. Find the largest and smallest numbers (List)
# Find the largest and smallest numbers in a non-empty list.

# Input:
# [12, -5, 34, 7, 0, 19]



# Expected Output:
# Largest: 34
# Smallest: -5


# Restriction: Do not use max(), min() or sorting.

# Hint: Start with the first element and compare it with the remaining elements.
l=list(map(int ,input("Enter List Element")))
max=l[0]
min=l[0]
for i in l:
    if l[i]>max:
        max=l[i]