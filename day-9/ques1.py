# ## **Section A: Python**

# ### **Q1. Divide a list into chunks (List)**

# Divide a list into smaller lists of size `k`. If the remaining elements are fewer than `k`, store them in the last chunk.

# **Input:**

# ```
# nums = [1, 2, 3, 4, 5, 6, 7, 8]k = 3
# ```

# **Expected Output:**

# ```
# [[1, 2, 3], [4, 5, 6], [7, 8]]

l=list(map(int,input("enter the value here").split()))
k=int(input("enter k ki value here"))

n=[]
# for i in range(len(l)):
#     if i<k:
#         m.append(l[i])
# print(m)

i=0
j=0
while i<len(l):
    m=[]
    while j<k:
        m.append(l[j])
        i=i+1
        j=j+1
    n.append(m)
print(n)


        

