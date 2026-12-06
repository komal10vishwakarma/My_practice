# ### Q5. Calculate student results (Functions)

# Create a function that accepts a list of five subject marks and returns the total marks, percentage and grade.

# Each subject carries 100 marks.

# Grading rules:

# | Percentage     | Grade |
# | -------------- | ----- |
# | 90 and above   | A     |
# | 75 to below 90 | B     |
# | 60 to below 75 | C     |
# | 40 to below 60 | D     |
# | Below 40       | Fail  |

# Input:

# ```python
# marks = [85, 76, 92, 68, 79]
# ```

# Expected Output:

# ```text
# Total Marks: 400
# Percentage: 80.0%
# Grade: B

def student():
    l=list(map(int,input("enter the marks of student").split()))
    t=len(l)
    total=0
    per=0
    for i in l:
        total=total+i
        per=total/t
    print("Total Marks:",total)
    print("Percentage:",per)
    if per>90:
        print("Grade:A")
    elif per<90 and per>75:
        print("Grade:B")
    elif per<75 and per>60:
        print("Grade:C")
    elif per<60 and per>40:
        print("Grade:C")
    else:
        print("Fail")
student()


            
