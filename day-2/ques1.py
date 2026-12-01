# Q1. Find the largest and smallest numbers (List)
# Find the largest and smallest numbers in a non-empty list.

# Input:
# [12, -5, 34, 7, 0, 19]



# Expected Output:
# Largest: 34
# Smallest: -5

l=list(map(int,input("enter the list element").split()))
max=l[0]
min=l[0]
for i in range(len(l)):
    if l[0]<l[i]:
        max=l[i]
print("Largest :",max)

m=l[0]
for i in l:
    if m>i:
        m=i
print("Smallest :",m)

