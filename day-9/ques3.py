

# ### **Q3. Remove unnecessary spaces (String)**

# Remove leading and trailing spaces from a sentence and replace multiple spaces between words with a single space.

# **Input:**

# ```
# s = "   Python   is    very   easy   "
# ```

# **Expected Output:**

# ```
# Python is very easy
# ```

# **Hint:** Check consecutive spaces or separate the sentence into words before rebuilding it.

s=input("enter the string...").strip()
u=s.split()
t=""
for j in u:
    t=t+" "+j
print(t)

