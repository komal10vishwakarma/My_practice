# Q2. Move zeros to the end (List)
# Move all zeros to the end of a list without changing the order of non-zero elements.

# Input:
# [0, 4, 0, 2, 7, 0, 5]



# Expected Output:
# [4, 2, 7, 5, 0, 0, 0]



# Hint: Collect non-zero elements separately and count the zeros.

l=list(map(int,input("enter the elemet").split()))
non_zero=[]
zero=[]
for i in l:
    if i==0:
        zero.append(i)
    else:
        non_zero.append(i)
print("Expected Output:")
print(non_zero+zero)