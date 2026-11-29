"""
Question 22: Write a program to demonstrate built-in exceptions - ZeroDivisionError and ValueError - with try-except-else-finally.
"""

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Enter valid numbers")
else:
    print("Result:", result)
finally:
    print("Program completed")
