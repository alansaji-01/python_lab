"""
Question 9: Write a program to find the second largest number from a tuple of 10 integers using function and without using built-in sort.
"""

def second_largest(t):
    largest = second = float("-inf")
    for n in t:
        if n > largest:
            second = largest
            largest = n
        elif largest > n > second:
            second = n
    return second

numbers = (10, 25, 40, 15, 60, 35, 50, 20, 5, 45)
print("Second Largest:", second_largest(numbers))
