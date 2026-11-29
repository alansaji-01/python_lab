"""
Question 14: Demonstrate use of module: Write a program to calculate area of circle and factorial of a number using module functions with exception handling for negative input.
"""

# Save the following functions in mymath.py:
# import math
# def circle_area(r):
#     return math.pi * r * r
# def factorial(n):
#     if n < 0:
#         raise ValueError("Negative number not allowed")
#     return math.factorial(n)

import mymath

try:
    r = float(input("Enter radius: "))
    n = int(input("Enter number: "))
    if r < 0:
        raise ValueError("Negative radius not allowed")
    print("Area:", mymath.circle_area(r))
    print("Factorial:", mymath.factorial(n))
except ValueError as e:
    print("Error:", e)
