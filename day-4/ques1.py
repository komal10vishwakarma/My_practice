# ### Q1. Find the second-largest element (List)

# Write a program to find the second-largest distinct number in a list containing at least two distinct numbers.

# Input:

# ```python
# [10, 45, 20, 45, 35, 15]
# ```

# Expected Output:

# ```text
# Second Largest: 35

l=list(map(int,input("enter the elements").split()))
largest=l[0]
x=[]

# for i in range(len(l)):
#     if l[i]<largest:
#         x.append(l[i])
#     else:
#         largest=l[i]
# print(x)
# print(largest)

# for i in l:
#     if i<largest:
#      x.append(i)
#     else :
#         largest=i
# print(largest)
# print(x)

for i in l:
    if i>largest:
        largest=i



second_largest=[]
for i in l:
    if i!=largest:
        second_largest.append(i)


sl=second_largest[0]
s=[]
for i in second_largest:
    if i>sl:
        sl=i
print("Second Largest:",sl)








