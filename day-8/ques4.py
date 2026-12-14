# **Q4. Find the sum of digits in a string (String)**

# Find all numerical digits in a string and calculate their sum individually.

# **Input:**

# ```
# s = "abc12xyz45p6"
# ```

# **Expected Output:**

# ```
# Sum: 18
# ```

# **Explanation:** 1 + 2 + 4 + 5 + 6 = 18

# **Hint:** Check whether each character is a digit before converting it into an integer.

s=input("enter the string here")
count=0
for i in s:
    if i.isdigit():
        count=count+int(i)
print("Sum:",count)
