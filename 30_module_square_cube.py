"""
Question 30: Create a module with 2 functions (square, cube). Import and use it in another program with exception handling for invalid input.
"""

# Save the following functions in mymodule.py:
# def square(n):
#     return n * n
# def cube(n):
#     return n * n * n

import mymodule

try:
    n = int(input("Enter a number: "))
    print("Square:", mymodule.square(n))
    print("Cube:", mymodule.cube(n))
except ValueError:
    print("Invalid input")
