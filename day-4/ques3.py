# ### Q3. Find the longest word (String)

# Write a program to find the longest word in a sentence and display its length. If multiple words have the same maximum length, display the first one.

# Input:

# ```text
# Python programming is interesting
# ```

# Expected Output:

# ```text
# Longest Word: programming
# Length: 11
# ```

# Hint: Separate the words and compare their lengths one by one.
s=input("enter the input").split()
long=len(s[0])
lw=""
for i in s:
    if len(i)>long:
        long=len(i)
        lw=lw+i
print("Longest Word:",lw)
print("Length:",long)