#  **Q5. Square of odd numbers (List Comprehension)**

# Create a new list containing the squares of only odd numbers from the original list.

# **Input:**

# ```
# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# ```

# **Expected Output:**

# ```
# [1, 9, 25, 49, 81]
# ```

# **Hint:** Combine a mathematical expression and a filtering condition.

l=list(map(int,input("enter the element here..").split()))
m=[]
for i in l:
    if i%2!=0:
        i=i*i
        m.append(i)
print(m)