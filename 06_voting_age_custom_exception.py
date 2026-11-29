"""
Question 6: Create a user-defined exception. Raise it if age entered for voting is less than 18, and handle it with try-except.
"""

class AgeError(Exception):
    pass


try:
    age = int(input("Enter age: "))
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age < 18:
        raise AgeError("Not eligible for voting")
    print("Eligible for voting")
except AgeError as e:
    print(e)
except ValueError:
    print("Please enter a valid non-negative age")
