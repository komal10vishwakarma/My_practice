# Q1. Find the sum of even and odd numbers (List)
# Write a Python program that accepts a list of integers and calculates the sum of even numbers and odd numbers separately.

# Input:
# [10, 15, 20, 25, 30, 35]



# Expected Output:
# Even Sum: 60
# Odd Sum: 75
l=list(map(int,input("enter the element here..").split()))
even_sum=0
odd_sum=0
for i in l:
    if i%2==0:
        even_sum=even_sum+i
    else:
        odd_sum=odd_sum+i
print("Even Sum:",even_sum)
print("Odd Sum:",odd_sum)
