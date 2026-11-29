"""
Question 6: Create a user-defined exception. Raise it if age entered for voting is less than 18, handle with try-except.
"""

class AgeError(Exception):
    pass

try:
    age = int(input("Enter age: "))
    if age < 18:
        raise AgeError("Not eligible for voting")
    print("Eligible for voting")
except AgeError as e:
    print(e)
