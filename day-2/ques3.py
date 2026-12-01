# Q3. Check palindrome (String)
# Check whether a word reads the same forward and backward. Ignore uppercase and lowercase differences.

# Input:
# Level


# Expected Output:
# Palindrome


# Hint: Convert the word into lowercase and compare it with its reverse.

s=input("enter the string").lower()
x=s[::-1]
if s==x:
    print("Palindrome")
else:
    print("Not Palindrome")

