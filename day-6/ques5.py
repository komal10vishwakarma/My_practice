# **Q5. Filter student records (Tuple)**

# You have a tuple containing student records. Each record contains a student's name, age and marks.

# Display the names and marks of students whose age is at least 18 and marks are at least 75. Store the selected records in a new tuple.

# **Input:**

# ```
# students = (    ("Amit", 19, 85),    ("Rahul", 17, 90),    ("Priya", 20, 78),    ("Neha", 18, 65),    ("Karan", 21, 92))
# ```

# **Expected Output:**

# ```
# (    ("Amit", 85),    ("Priya", 78),    ("Karan", 92))
# ```

# **Hint:** Unpack each student record, check both conditions and collect the required values.

# **Learning focus:** Nested tuples, tuple unpacking and immutability.

students = (("Amit", 19, 85),("Rahul", 17, 90),    ("Priya", 20, 78),("Neha", 18, 65), ("Karan", 21, 92))
new=()
for x in students:
        if x[1]>18 and x[2]>=75:
            new=new+(x[0],x[2])
print(new)

