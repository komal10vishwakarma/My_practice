# ### **Q1. Find leader elements**

# An element is a leader if it is greater than every element to its right. The last element is always a leader.

# **Input:**

# ```
# nums = [16, 17, 4, 3, 5, 2]
# ```

# **Output:**

# ```
# [17, 5, 2]
# ```

# **Hint:** Traverse from right to left while maintaining the maximum element.

# **Target:** O(n).
nums=list(map(int,input("enter the elements here..").split()))
b=[]
for i in range(len(nums)):  
    if i==0:
        if nums[i]>nums[i+1]:
            b.append(nums[i])

    elif i==len(nums)-1:
        b.append(nums[i])

    else:
        if nums[i-1]<nums[i] and nums[i]>nums[i+1]:
            b.append(nums[i])
        
    
print(b)



