# ### **Q1. Merge two lists alternately (List)**

# Write a Python program to merge two lists by taking one element from each list alternately.

# If one list is longer than the other, append its remaining elements at the end.

# **Input:**

# ```
# a = [10, 20, 30, 40, 50]b = [1, 2, 3]
# ```

# **Expected Output:**

# ```
# [10, 1, 20, 2, 30, 3, 40, 50]
l=list(map(int,input("enter the list item here").split()))
m=list(map(int,input("enter the list item here").split()))
c=[]
for i in range(len(l)):
    for j in range(len(m)):
        if i==j:
            c.append(l[i])
            c.append(m[j])
    
print(c)


    

