# ### **Q1. Find the running sum (List)**

# Create a new list in which every element represents the sum of all elements up to its current index.

# **Input:**


# nums = [2, 4, 6, 8, 10]
# **Expected Output:**

# ```
# [2, 6, 12, 20, 30]
# ```

# Original list → Running sum list

# **Hint:** Maintain a variable that stores the cumulative sum.

# **Restriction:** Do not use nested loops or `sum()`.

l=list(map(int ,input("enter the list element..").split()))
m=[]
s=0
for i in range(len(l)):
    s=s+l[i]
    m.append(s)
print(m)
    

