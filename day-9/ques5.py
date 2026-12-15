# ### **Q5. Safe division calculator (Exception Handling)**

# Create a program that accepts two numbers from the user and performs division.

# Handle invalid numerical input and division by zero without crashing the program.

# **Test Case 1:**

# ```
# Enter first number: 20
# Enter second number: 4
# ```

# **Expected Output:**

# ```
# Result: 5.0
# ```

# **Test Case 2:**

# ```
# Enter first number: 20
# Enter second number: 0
# ```

# **Expected Output:**

# ```
# Cannot divide by zero
# ```

# **Test Case 3:**

# ```
# Enter first number: abc
# Enter second number: 5
# ```

# **Expected Output:**

# ```
# Invalid input
# ```

# **Hint:** Different types of runtime errors can be handled using separate exception blocks.

# **Restriction:** Use `try` and `except`.

try:
    a=int(input("enter the value of frist "))
    b=int(input("enter the value of second "))
    c=a/b
    print(c)
except ZeroDivisionError as e:
    raise Exception (e)
except:
    raise Exception("Invalid input")

