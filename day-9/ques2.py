# Q2. Merge two sorted lists (List)**

# You are given two lists that are already sorted in ascending order. Merge them into a single sorted list.

# **Input:**

# ```
# a = [1, 4, 7, 10]b = [2, 3, 6, 8, 12]
# ```

# **Expected Output:**

# ```
# [1, 2, 3, 4, 6, 7, 8, 10, 12]

l1=list(map(int,input("enter the list 1 items..").split()))
l2=list(map(int,input("enter the list 2 items..").split()))
m=[]
i=0
j=0
while i<len(l1):
    m.append(l1[i])
    m.append(l2[j])
    i=i+1
    j=j+1
print(m)


    


