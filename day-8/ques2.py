# ### **Q2. Find all pairs with a given sum (List)**

# Find the indexes of all pairs of elements whose sum equals the target. Each pair must have indexes `i < j`.

# **Input:**

# ```
# nums = [4, 7, 1, 9, 3]target = 10
# ```

# **Expected Output:**

# ```
# [(1, 4), (2, 3)]
# ```

# **Explanation:**

# - 7 + 3 = 10
# - 1 + 9 = 10

# **Hint:** Compare each element with the elements appearing after it.

l=list(map(int ,input("enter the list element..").split()))
target=int(input("enter the target number here"))
m=[]
i=0
while i<len(l):
    j=len(l)-1
    while j<len(l):
        if i+j==target and i!=j:
            m.append((i,j))
        j=j-1
    i=i+1
print(m)