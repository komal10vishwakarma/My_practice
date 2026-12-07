# **Q3. Capitalize the first letter of every word (String)**

# Write a Python program to convert the first character of every word into uppercase and the remaining characters into lowercase.

# **Input:**

# ```
# pYTHON is A powerful LANGUAGE
# ```

# **Expected Output:**

# ```
# Python Is A Powerful Language
s=input("enter the string").lower()
t=s.split()
g=[]
i=0
while i<len(t):
    x=t[i]
    finl=x[0].upper()+x[1:]
    g.append(finl)
    i=i+1
print(" ".join(g))       
        




        
        
 