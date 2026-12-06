# ### Q4. Find the first non-repeating character (String)

# Write a program to find the first character that appears only once in a string.

# If no such character exists, display `Not Found`.

# Input:

# ```text
# aabbcddee

# Expected Output:
# c
# ```

# Additional test case:
# aabbcc
# ```

# Expected Output:
# Not Found
# ```

# Hint: Find the frequency of each character and then check the characters in their original order.

s=input("enter the string elements").split()
l=list(s)

d={}
for i in s:
    d[i]=s.count(i)
print(d)

for k,v in d.items():
    if v==1:
        print(k)
        
    














