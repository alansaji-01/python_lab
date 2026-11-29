"""
Question 9: Find the second largest distinct number from a tuple of 10 integers using a function and without using built-in sort.
"""

def second_largest(numbers):
    largest = second = None

    for number in numbers:
        if largest is None or number > largest:
            second = largest
            largest = number
        elif number != largest and (second is None or number > second):
            second = number

    if second is None:
        raise ValueError("At least two distinct numbers are required")
    return second


numbers = (10, 25, 40, 15, 60, 35, 50, 20, 5, 45)
print("Second Largest:", second_largest(numbers))
